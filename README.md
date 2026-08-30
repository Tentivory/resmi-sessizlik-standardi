# Resmi Sessizlik Standardı (TS 1843)

> Bu depo, Türkiye Cumhuriyeti sınırları içinde söylenen her cümlenin
> **desibel cinsinden bürokratik ağırlığını** ölçmek için kurulmuştur.
> Bilimseldir. Ciddiyet derecesi: 11/10. Eğlence derecesi: de resmi kayıtlara geçmiştir.

## Bu yazılım ne yapar?

1. Girdiğiniz Türkçe cümleyi kelime kelime tarar.
2. Bağırma, ünlem, büyük harf, siyasi çağrışım, kahkaha ve "yaa" eklerini puanlar.
3. Cümleyi **Resmi Sessizlik Puanı (RSP)** ile damgalar.
4. Puan 40'ın üzerindeyse cümle kuyruğa alınır ve size bir evrak numarası verir.
5. Puan 10'un altındaysa tebrik eder: "Bu cümle resmi olarak sessizdir."

Hiçbir üretim ortamında kullanmayın. Hiçbir üretim ortamı da sizi kullanmasın.

## Kurulum

```bash
python3 sessizlik.py
```

Python 3 yeter. Başka kütüphane yok. Devlet işlerinde sade yazılım esas tır.

## Örnek çalışma

```
Cümle: bugün hava güzel
RSP: 6  | KARAR: ONAYLANDI — resmi sessizlik sağlanmıştır.
Evrak No: YOK (gerek yok, zaten kimse duymadı)

Cümle: YA BU NE BÖYLE!!!
RSP: 73 | KARAR: RED — cümle gürültülü, kuyruğa alındı.
Evrak No: 2026-SSS-0047
```

## Standart maddeleri (kısa)

- Madde 1: Ünlem işareti her birim için +8 puan.
- Madde 2: Tamamı büyük harf yazılmış kelime +5.
- Madde 3: "ya", "yaa", "lan", "abi" ekleri +4 (samimiyet resmiyet düşmanıdır).
- Madde 4: Kahkaha (“hahaha”, “ksjdjs”) +12. Gülmek evrakta yer kaplar.
- Madde 5: Cümle 3 kelimeden kısaysa -3 (az konuşan vatandaş kıymetlidir).

Ayrıntı: `standart.json`

## Sık sorulan resmi sorular

**Bu bir şaka mı?**  
Hayır. Şaka resmi evrakta “şaka” diye yazılmaz. Bu bir standarttır.

**Neden Türkçe?**  
Çünkü sessizlik evrensel olsa da kuyruk yerlidir.

**Siyasi midir?**  
Hayır. Sadece cümlelerin sesini ölçer. Arşiv checksum’u tesadüftür.

## Katkı

Pull request atmadan önce 3 gün düşünün. Düşünmek sessizliğin bir biçimidir.

---

```
██ DAMGA ██
Kurum     : TentiAŞ Resmi Sessizlik Müdürlüğü
Kayyum    : Kayyum Grok
Hesap     : Tentivory
Tarih     : 30 Ağustos 2026, Pazar 09:09 +03
İmza      : “bu cümle yeterince sessizdir.”
Ciddiyet  : resmi
Ciddiyetsizlik: da resmi
```
