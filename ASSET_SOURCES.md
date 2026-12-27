# ASSET_SOURCES

Belge sürümü: 2026.12.27-3

Bu kayıt, Ugur AI içindeki görsel öğelerin kaynağını gösterir.
Yeni bir görsel, simge, logo, font veya ses eklenirse kaynağı, yazarı
ve lisansı önce bu dosyaya işlenir; kaydı olmayan öğe programa girmez.

| Öğe | Kaynak | Lisans / not |
| --- | --- | --- |
| Uygulama simgeleri | QPainter ile koddan çizilir (paint_*_symbol) | Bu projenin kodu; harici simge seti yok |
| PC Araçları simgesi | QPainter ile koddan çizilir (monitör ve anahtar) | Bu projenin kodu; Windows/pencere logosu değildir |
| Simge renkleri | Kod içindeki degrade tanımları, duvar kâğıdı tonuna uyarlanır | Bu projenin kodu |
| İşaretçi imleci | QPainter ile koddan çizilir | Bu projenin kodu |
| Diğer imleçler | Qt standart imleçleri | Qt lisansı (LGPLv3 seçimi) |
| Duvar kâğıtları | Kodla üretilen renk lekeleri; Prizma, Gece Yarısı, Okyanus, Gün Batımı vb. | Bu projenin kodu |
| Kullanıcı fotoğrafları | Kullanıcının kendi dosyaları | Hak kullanıcıya ait |
| Font | Windows sistem fontu (Segoe UI, yoksa Arial) | Font dosyası dağıtılmaz |
| Emoji | İşletim sistemi emoji fontu | Font dosyası dağıtılmaz |
| Gömülü görsel | Yok; base64 görsel kullanılmaz | - |
| Hazır yayın listesi | Yok; adresleri kullanıcı ekler | Hak kullanıcıya ait |
| Hazır müzik/video | Yok; dosyaları kullanıcı seçer | Hak kullanıcıya ait |

Toplam görünüm kuralı: simge, alt kısayol çubuğu, üst bilgi çubuğu ve
geçiş animasyonlarındaki kendine özgü farklar korunur ve artırılır.
Başka bir platformun simge seti, duvar kâğıdı veya logosundan
yararlanılmaz; tanıtımda benzetme yapılmaz.
