# Ugur AI

Sürüm: 1.0.0
Belge sürümü: 2026.12.27-4

> Bu dosya, uygulama açılışında `%APPDATA%\Ugur AI` klasöründe otomatik
> güncellenir. Kişisel notlarını bu dosyaya yazma; güncelleme üzerine yazar.

## Bağımsızlık bildirimi

Ugur AI bağımsız bir projedir. Herhangi bir telefon üreticisi, işletim
sistemi sağlayıcısı, uygulama platformu veya bu belgede adı geçen başka
bir marka sahibiyle bağlantılı değildir; onlar tarafından desteklenmez,
onaylanmaz ve onların ürünü değildir.

Üçüncü taraf adları bu belgede ve programda yalnızca tanımlayıcı amaçla
kullanılır: hangi dosya biçiminin açıldığını, hangi harici aracın
çalıştırıldığını veya hangi hizmete bağlanıldığını belirtmek için.
Bütün markalar sahiplerine aittir.

Windows, Microsoft'un markasıdır. Ugur AI ve içindeki PC Araçları
uygulaması Microsoft ile bağlantılı değildir; Microsoft tarafından
desteklenmez, onaylanmaz ve Microsoft'un ürünü değildir. Windows adı,
yalnızca PC Araçları'nın Windows için olduğunu ve hangi sistem
bileşeninin kullanıldığını belirtmek amacıyla tanımlayıcı olarak
kullanılır; Windows logosu veya pencere logosu kullanılmaz.

## Bu program nedir?

Ugur AI, Windows masaüstünde telefon biçimli tek bir pencere içinde
çalışan, Türkçe ve İngilizce arayüzlü kişisel bir uygulama kabuğudur. Python ve
PySide6/Qt ile yazılmıştır. Kendi uygulamaları tek ana ekrandan açılır;
veriler varsayılan olarak kullanıcının kendi bilgisayarında saklanır.

## Yapım şekli ve yapay zekâ desteği

Ugur AI, Uğur ERGÜN tarafından Meta AI (Meta Platforms, Inc.'in yapay
zekâ asistanı) ile birlikte, bir nevi ortak çalışmayla oluşturulmuştur;
kodun, arayüz metinlerinin ve belgelerin önemli bir bölümü Meta AI'ın
yardımıyla üretilmiştir. Daha sonraki bazı düzenleme ve belge
çalışmalarında başka yapay zekâ kodlama asistanlarından da
yararlanılmıştır. Programın bütün proje yönetimi, yönlendirme, seçim
ve yayın kararları Uğur ERGÜN'e aittir. Meta Platforms, Inc. bu
projeyle bağlantılı değildir; projeyi desteklemez ve onaylamaz.
Hakların kapsamı ve yapay zekâ çıktılarının telif durumu ülkelere göre
değişebilir; bu belgelerdeki lisans, Uğur ERGÜN'ün sahip olduğu haklar
ölçüsünde verilir. Ayrıntı: `COPYRIGHT.md` / `TELIF.tr.md`.

## Kendine özgü görsel kimlik

- Uygulama simgeleri harici bir simge setinden alınmaz; QPainter ile
  koddan çizilir ve degrade renkleri seçili duvar kâğıdının baskın
  tonuna uyarlanır.
- Duvar kâğıtları kodla üretilir ve kendi adlarını taşır (Prizma,
  Gece Yarısı, Okyanus, Gün Batımı gibi).
- Pencerenin üstünde sürükleme hapı, altında "Ugur AI" imzası ve
  ana ekrana dönüş çizgisi bulunur.
- Alt kısayol çubuğu, üst bilgi çubuğu, uygulama geçişleri ve
  animasyonlar bu projeye özgü ölçü ve davranışlarla tanımlanır.
- Uygulama adları Türkçe arayüzde Telefon, Mesajlar, Mail, Fotoğraflar,
  Eğlence, Dönüştürücü, Notlar, Hava Durumu, Ayarlar ve PC Araçları.

Tanıtım ve ekran görüntülerinde bu kimlik korunur: program başka bir
platformun ürünü gibi sunulmaz, başka markaların logoları veya rozetleri
kullanılmaz, ekran görüntülerinde Ugur AI adı görünür bırakılır.

## Uygulamalar

### Telefon
Kimliğim kartı (kullanıcı adı ve güvenlik etiketi), arkadaş listesi ve
gelen istekler. Arama ekranı yerel arayüz akışıdır; operatör şebekesi
üzerinden gerçek telefon araması başlatmaz.

### Mesajlar
Yerel konuşmalar ve mesajlar. Bulut aktarımı varsayılan olarak
kapalıdır ve yapılandırılmamıştır; gerçek SMS göndermez.

### Mail
IMAP/SMTP ile çok hesaplı posta. Bağlantılarda TLS ve sertifika
doğrulaması zorunludur. Uygulama şifresi dosyaya yazılmaz; keyring ile
Windows Credential Manager içinde saklanır. İsteğe bağlı şifreli yerel
veritabanı için SQLCipher paketi ayrıca kurulur.

### Fotoğraflar
Yerel galeri, kırpma ve düzenleme, duvar kâğıdı seçimi. Fotoğraflar
kullanıcının cihazında saklanır.

### Eğlence
Yerel müzik ve video oynatma; kullanıcının kendi eklediği radyo/TV
adresleri ve listeleri. Program hazır yayın listesi veya yayın adresi
içermez. Eklenen yayınları dinleme/izleme hakkı kullanıcıya aittir.

### Dönüştürücü
Görsel, ses, video, belge, metin/veri, e-kitap, arşiv ve kodlama
dönüşümleri. Yerleşik dönüşümler Python standart kütüphanesi,
PySide6/Qt ve varsa Pillow ile yapılır. Ses/video için FFmpeg, Office
belgeleri için LibreOffice, e-kitap için Calibre ve 7z/rar için 7-Zip
pakete gömülmez; yalnızca kullanıcının bilgisayarında kuruluysa
çalıştırılır, istenirse winget ile kullanıcı kurar. Kurulumdan önce
lisans bağlantısını gösteren ayrı onay penceresi açılır; kullanıcı
kabul etmezse kurulum başlamaz ve winget sözleşme kabul bayrakları
kullanılmaz. Şifre, DRM ve kopya
koruması aşılmaz. Kullanıcı yalnızca hakkına sahip olduğu dosyayı
dönüştürmelidir.

### Notlar
Yerel notlar; metin, görsel ve ses kaydı blokları. Ses kaydı mikrofon
izni gerektirir ve cihazda saklanır.

### Hava Durumu
Konum arama ve tahmin verisi Open-Meteo hizmetinden alınır.
Weather data by Open-Meteo.com (adapted) · CC BY 4.0.
Ücretsiz uç noktalar hizmet şartlarına göre ticari olmayan kullanım
içindir; ticari dağıtımdan önce güncel şartlar ve uygun plan kontrol
edilmelidir.

### Ayarlar
Profil ve kimlik, görünüm, duvar kâğıdı, ana ekran düzeni, uygulama
davranışı, Türkçe/İngilizce dil seçimi, hakkında ve lisans bilgileri.

### PC Araçları
Windows için sistem bilgisi, sürücü indirme sayfalarına bağlantılar,
winget ile güncelleme, hızlandırma ve önyüklenebilir USB hazırlama.
Microsoft ile bağlantılı resmi bir araç değildir.
- PC Hızlandır: Windows için hızlandırma ayarları uygular. Chris Titus
  Tech WinUtil pakete gömülmez; kullanıcı onay ekranında kabul ederse
  sabit sürüm resmi kaynağından indirilir, özeti doğrulanır ve
  yönetici olarak çalıştırılır.
- PC Format USB Hazırla: Windows 11 ISO için önyüklenebilir USB
  hazırlar. Rufus pakete gömülmez; sabit sürüm resmi kaynağından
  indirilir ve imzası doğrulanır. USB yazma, seçili sürücüdeki verileri
  siler; sürücüyü ve ISO dosyasını dikkatle kontrol et.
- Uygulama güncellemeleri: Updates kartı güncellemeyi kendiliğinden
  başlatmaz. Önce `winget upgrade --include-unknown` listesi ve onay
  penceresi gösterilir. Toplu güncelleme
  `winget upgrade --all --include-unknown` komutuyla, sözleşme kabul
  bayrakları olmadan görünür konsolda çalışır; paket veya kaynak
  sözleşmesi sorulursa kullanıcı konsolda kendisi karar verir.
- Bu araçlar sistem ayarlarını değiştirebilir. Yedek almadan ve neyin
  uygulanacağını okumadan çalıştırma.

## Çalıştırma ve paketleme notları

- Kaynak kod Python ve PySide6/Qt gerektirir. Bu sürüm
  PySide6/Qt/shiboken6 6.12.1 ve Qt Multimedia ile gelen FFmpeg 9.0.2
  (n9.0.2) kütüphaneleriyle paketlenmiştir; gerçek sürümler açılışta
  `Licenses/00-RUNTIME-INVENTORY.txt` içine yazılır.
- Pillow 13.0.0 ve psutil 7.2.2 pakete gömülüdür. Mail için
  keyring 25.7.0 gereklidir. SQLCipher isteğe bağlıdır ve pakette
  yoktur. requests 2.34.2 pakete gömülüdür; yalnızca kapalı bulut
  aktarımı etkinleştirilirse çalışır.
- Portable paket tek dosya portable exe'dir (PyInstaller onefile);
  Python ve Qt kütüphaneleri exe'nin içine gömülüdür. Qt DLL'leri her
  çalıştırmada yeniden oluşturulan geçici bir `_MEI` klasörüne açılır;
  UPX kullanılmaz. Qt'yi değiştirilmiş bir sürümle kullanmak isteyen,
  kaynak kodu ve `build_portable.py` ile exe'yi yeniden derleyebilir.
- Kaynak deposunun ve sürüm sayfasının kökünde de README,
  THIRD_PARTY_NOTICES ve Licenses klasörü bulunur. AppData içindeki
  kopya bunların yerini tutmaz.

## Veri konumu

Kullanıcı verileri ve belgeler `%APPDATA%\Ugur AI` içinde tutulur:
ayarlar, mesajlar, arkadaşlar, fotoğraflar, notlar ve not medyası,
hava durumu, eğlence kitaplığı, posta hesap kayıtları ve posta önbelleği.
Posta şifreleri bu klasörde değildir; Windows Credential Manager'dadır.

Aynı klasörde şu belgeler güncel tutulur:
- `README.md` (bu dosya)
- `THIRD_PARTY_NOTICES`
- `ASSET_SOURCES.md`
- İngilizce karşılıklar: `README.en.md`, `THIRD_PARTY_NOTICES.en`,
  `ASSET_SOURCES.en.md`, `COPYRIGHT.md` ile Türkçe `TELIF.tr.md`,
  `LISANS.tr.md`; `Licenses/en/` ve Hizmet Şartları / Gizlilik
  metinlerinin İngilizce sürümleri
- `Licenses/` (bileşen lisans bilgileri, tam lisans metinleri ve
  kurulu paketlerden kopyalanan lisans dosyaları)

## Gizlilik ve ağ bağlantıları

- Dönüştürücü dosyayı çevrimiçi servise göndermez.
- Hava durumu: Program açılışta ve açık kaldığı sürece yaklaşık
  10 dakikada bir, seçili konum (varsayılan: Ankara) için Open-Meteo'ya
  istekte bulunur; Hava Durumu uygulamasını açmanız gerekmez. Konum
  arama metni ve koordinatlar Open-Meteo'ya gider.
- Mail, kullanıcının tanımladığı posta sunucularına bağlanır.
- Eğlence, kullanıcının eklediği yayın adreslerine bağlanır.
- Onay verilirse WinUtil ve Rufus resmi kaynaklarından indirilir;
  winget güncellemesi ve sürücü sayfaları ilgili sağlayıcılara bağlanır.
- Bulut mesaj aktarımı kapalıdır; etkinleştirilirse yapılandırılan
  sunucuya bağlanır.

## Lisanslar

Ugur AI'ın kendi kodu GNU Genel Kamu Lisansı sürüm 3 veya sonrası
(GPL-3.0-or-later) altındadır; tam metin `LICENSE` dosyasındadır. Bu
lisans kodu kullanma, inceleme, değiştirme ve yeniden dağıtma hakkı
verir. Üçüncü taraf bileşenlerin bildirimleri `THIRD_PARTY_NOTICES`
içinde, bileşen bazında ayrıntılar ve tam lisans metinleri
(`GPL-3.0.txt`, `LGPL-3.0.txt`, `LGPL-2.1.txt`, `Apache-2.0.txt`,
`MPL-2.0.txt`) `Licenses` klasöründedir. Program içinden
Ayarlar > Lisans ve Telifler sayfasına da bakılabilir.

## Sorumluluk notu

Program olduğu gibi sunulur. Özellikle USB yazma, hızlandırma
ayarları ve toplu güncelleme gibi işlemler veri kaybına veya sistem
değişikliğine yol açabilir; onay ekranlarını okumak ve yedek almak
kullanıcının sorumluluğundadır.

## Belgelerin bakımı

- Her görselin kaynağı `ASSET_SOURCES.md` dosyasında kayıtlıdır.
- Üçüncü taraf bileşenlerin bildirimleri `THIRD_PARTY_NOTICES` ve
  `Licenses` klasöründe tutulur.
- Sabit sürümlü harici araçların adresi, özet/imza bilgisi ve lisansı
  aynı kayıtta birlikte yazılır.
