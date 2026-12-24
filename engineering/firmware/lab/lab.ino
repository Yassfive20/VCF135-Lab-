#include <Arduino.h>
// Arduino ESP32, XIAO ESP32C3. Isolated software demonstrator only.
// Serial 'b' simulates physical brew, 'x' simulates release. No GPIO writes.
#include <WiFi.h>
#include <WebServer.h>
#include <esp_system.h>
#include "engine.h"
#include "ui.h"
using namespace lab;
WebServer web(80);
Engine engine;
Recipe pending{{{150,40},{600,80},{300,50}}};
char key[17];
constexpr bool pressureFixture=false, flowFixture=false;
volatile uint32_t edges=0;
void ARDUINO_ISR_ATTR countEdge(){edges=edges+1;}
bool held=false;
uint32_t lastTick;
void changeRecipe(){
  if(web.header("X-Lab")!="1" || web.args()!=6){web.send(400,"text/plain","Invalid request");return;}
  if(held){web.send(409,"text/plain","Release simulation first");return;}
  Recipe candidate{};
  for(int i=0;i<3;i++){
    unsigned v[2]={};
    for(int j=0;j<2;j++){
      String raw=web.arg(String(j?"d":"t")+i);
      if(!raw.length()||raw.length()>3){web.send(400,"text/plain","Invalid length");return;}
      for(unsigned k=0;k<raw.length();k++){
        if(raw[k]<'0'||raw[k]>'9'){web.send(400,"text/plain","Integers only");return;}
        v[j]=10*v[j]+raw[k]-'0';
      }
    }
    candidate.step[i]={v[0]*50,v[1]};
  }
  if(!candidate.valid()){web.send(422,"text/plain","Check duty and duration");return;}
  pending=candidate;web.send(200,"text/plain","Saved until reboot");
}
void statusPage(){
  const char* names[]={"Locked","Idle","Factory","Profile","Complete","Fault"};
  String raw;
  if(pressureFixture){
    int mv=analogReadMilliVolts(4);
    if(plausible(true,mv)) raw+=String(" / ADC mV ")+mv;
    else raw+=" / ADC out of range";
  }
  if(flowFixture)raw+=String(" / raw edges ")+uint32_t(edges);
  String json=String("{\"status\":\"")+names[engine.state]+" / "+engine.duty+"% / "+engine.issued+" requests in "+engine.elapsed+" cycles"+raw+"\",\"values\":[";
  for(int i=0;i<3;i++){
    if(i)json+=",";
    json+=String(pending.step[i].cycles/50)+","+pending.step[i].percent;
  }
  web.sendHeader("Cache-Control","no-store");
  web.send(200,"application/json",json+"]}");
}
void setup(){
  Serial.begin(115200);
  if(flowFixture){pinMode(6,INPUT_PULLUP);attachInterrupt(6,countEdge,RISING);}
  WiFi.mode(WIFI_AP);

  snprintf(key,sizeof(key),"%08lx%08lx",(unsigned long)esp_random(),(unsigned long)esp_random());
  if(!WiFi.softAP("VCF125-Bench",key)){engine.missingClock();for(;;)delay(100);}
  Serial.println(key);Serial.println(WiFi.softAPIP());
  const char* headers[]={"X-Lab"};
  web.collectHeaders(headers,1);
  web.on("/",HTTP_GET,[](){web.send_P(200,"text/html",page);});
  web.on("/recipe",HTTP_POST,changeRecipe);
  web.on("/state",HTTP_GET,statusPage);
  web.begin();lastTick=millis();
}
void loop(){
  web.handleClient();
  uint32_t now=millis();
  if(Serial.available()){
    int c=Serial.read();
    if(c=='x'){held=false;engine.tick(now,{true,false,false,false},pending);}
    if(c=='b' && engine.state==Idle)held=true;
    if(c=='?')Serial.println(key);
  }
  if(now-lastTick>=20){
    if(held && now-lastTick>22)engine.missingClock();
    lastTick=now;
    engine.tick(now,{true,held,held,held},pending);
  }
  delay(1);
}
