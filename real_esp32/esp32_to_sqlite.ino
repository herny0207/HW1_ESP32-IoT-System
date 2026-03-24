#include <HTTPClient.h>
#include <SimpleDHT.h>
#include <WiFi.h>

// 1. 請更換為您的 WiFi 資訊
const char *ssid = "benhome";
const char *password = "l55256636";

// 2. 請更換為您電腦的 IP 位址 (在 cmd 輸入 ipconfig 查看)
// 例如: "http://192.168.1.10:5000/update"
const char *serverUrl = "http://192.168.0.111:5000/update";

// DHT11 接在 GPIO 4
int pinDHT11 = 4;
SimpleDHT11 dht11(pinDHT11);

void setup() {
  Serial.begin(115200);
  delay(1000);

  // Connect to WiFi
  Serial.print("Connecting to WiFi: ");
  Serial.println(ssid);
  WiFi.begin(ssid, password);

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("");
  Serial.println("WiFi connected successfully!");
  Serial.print("IP address: ");
  Serial.println(WiFi.localIP());
}

void loop() {
  byte temperature = 0;
  byte humidity = 0;
  int err = SimpleDHTErrSuccess;

  // Read DHT11
  if ((err = dht11.read(&temperature, &humidity, NULL)) !=
      SimpleDHTErrSuccess) {
    Serial.print("Read DHT11 failed, error code=");
    Serial.println(err);
    delay(2000);
    return;
  }

  Serial.print("Read OK: Temp ");
  Serial.print((int)temperature);
  Serial.print(" *C, Humd ");
  Serial.print((int)humidity);
  Serial.println(" %");

  // 發送資料至電腦
  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;

    // 組合成網址: http://IP:5000/update?temp=xx&humd=xx
    String fullUrl = String(serverUrl) + "?temp=" + String((int)temperature) +
                     "&humd=" + String((int)humidity);

    Serial.print("Sending data to: ");
    Serial.println(fullUrl);

    http.begin(fullUrl);
    int httpCode = http.GET();

    if (httpCode > 0) {
      String payload = http.getString();
      Serial.print("Server status: ");
      Serial.println(payload);
    } else {
      Serial.print("Send failed, error code: ");
      Serial.println(httpCode);
    }
    http.end();
  } else {
    Serial.println("WiFi Disconnected");
  }

  // 每 10 秒讀取一次
  delay(10000);
}
