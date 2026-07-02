# 🔥 HACK TOOLS SUITE v1.0

Professional Penetration Testing Toolkit - Tüm Araçlar Bir Arada

## 🛠️ İçerilen Araçlar

### 1. **Port Scanner** 🔍
- TCP port taraması
- Multi-threading desteği
- Common ports deteksiyonu
- Özelleştirilebilir port aralığı

```bash
python3 port_scanner.py 192.168.1.1 -s 1 -e 1000 -t 100
```

### 2. **IP Locator** 📍
- IP coğrafi konum bilgisi
- ISP bilgisi
- Reverse DNS lookup
- Timezone bilgisi

```bash
python3 ip_locator.py 8.8.8.8
python3 ip_locator.py 8.8.8.8 -r
```

### 3. **Subdomain Finder** 🌐
- Subdomain enumeration
- Certificate Transparency kullanımı
- Multi-threading desteği
- Custom wordlist desteği

```bash
python3 subdomain_finder.py example.com
python3 subdomain_finder.py example.com -c
python3 subdomain_finder.py example.com -t 100
```

### 4. **Hash Generator** 🔐
- MD5, SHA-1, SHA-256, SHA-512
- BLAKE2b hashing
- Base64 encode/decode
- Hex encode/decode
- Dosya hashing desteği

```bash
python3 hash_tools.py "merhaba" -a sha256
python3 hash_tools.py "merhaba" -a base64
python3 hash_tools.py -f document.txt -a sha256
```

### 5. **Network Analyzer** 🔗
- Network analizi
- Subnet hesaplamaları
- Host listeleme
- CIDR notasyonu
- Subnetting

```bash
python3 network_analyzer.py 192.168.1.0/24
python3 network_analyzer.py 192.168.1.0/24 -l 20
python3 network_analyzer.py 192.168.1.0/24 -s 4
```

### 6. **Wordlist Generator** 📝
- Temel ve gelişmiş wordlist oluşturma
- Leetspeak desteği
- Özel karakterler
- Dosyaya kaydetme

```bash
python3 wordlist_generator.py password -m basic
python3 wordlist_generator.py password -m advanced -o wordlist.txt
```

## 📋 Kurulum

### Gereksinimler
- Python 3.6+
- pip3

### Adımlar

1. **Repository'yi klonla**
```bash
git clone https://github.com/bckahriman/hack-tools.git
cd hack-tools
```

2. **Dependencies yükle**
```bash
pip3 install -r requirements.txt
```

3. **Ana menüyü çalıştır**
```bash
python3 main.py
```

Veya doğrudan araçları çalıştır:
```bash
python3 [araç_adı].py [parametreler]
```

## 📦 Dependencies

```
requests>=2.28.0
dnspython>=2.3.0
colorama>=0.4.6
beautifulsoup4>=4.11.0
```

## ⚠️ YASAL UYARI

Bu araçlar **SADECE** şu amaçlar için kullanılabilir:

✅ **Yasal Kullanımlar:**
- Kendi sistemleriniz üzerinde test
- Yazılı izin aldığınız sistemler
- Eğitim ve laboratuvar ortamları
- Yetkili penetration testing

❌ **Yasal Olmayan Kullanımlar:**
- İzin olmaksızın başka sistemlere erişim
- Yetkisiz port taraması
- Veri hırsızlığı
- Sistemlere zarar verme

**Kullanıcı sorumluluk altında bu araçları kullanır.**

## 🔐 Güvenlik Notları

1. **Sorumlu Açıklama (Responsible Disclosure)**: Bulduğunuz zafiyetleri ilgili kuruluşa bildiriniz
2. **Kanuni Çerçevede Kalınız**: Her zaman yerel yasaları kontrol ediniz
3. **Etik Kuralları Takip Ediniz**: Penetration testing standartlarına uyunuz

---

**Disclaimer:** Bu proje eğitim amaçlı tasarlanmıştır. Yetkisiz erişim ve sistem manipülasyonu yasal suçtur.
