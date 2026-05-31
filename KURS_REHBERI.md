# 1. Github Deposu

Projenizi mutlaka bir *Git* deposunda (repo) tutmalısınız.

1. Github platformunda hesap aç
2. repositories kısmından bir repo oluştur
3. örneğin mini-rag-with-alrawi

# 2. Git İndir

Git yazılımını indir

Onların resmi sayfasını ziyaret ederek kurman gerek

[Git](https://git-scm.com/)

İndirdikten sonra aşağıdaki komutu CMD ekranında çalıştırarak sürümünü öğrenin

```bash
git --version
```

# 3. Projeyi Bağlan

1. Oluşturduğunuz repoya giderek `code` butonundan linkini kopyalayın
2. Bilgisayarınızda projeyi kurmak istediğiniz klasöre gidin ve terminalde aşağıdaki komutu çalıştırın
    
    ```bash
    git clone <repo linki> mini-rag-app
    ```
    

Eğer yetki hatası verirse github’a gidin ve `settings` → `Developer Settings` → `Tokens` → `Generate New Token` diyerek bir token üretin ve kopyalayın. Terminal şifre sorduğunda bu token'ı yapıştırın.

# Editör

Videodaki gibi **Visual Studio Code (VS Code)** kullanabilirsiniz. Resmi web sitesinden indirip kurulumunu yapın.

[](https://code.visualstudio.com/download)

# Miniconda
## İndirme ve Kurulum
Python'u kurarken `Miniconda` bizlere çok güzel araçlar sağlayabilir. Onu indirmek için aşağıdaki linki kullanacağız
1. anaconda.com/download adresine git, kayıt ol, Windows 64-bit Graphical Installer seç
2. İndirilen .exe'ye çift tıkla
3. Just Me (Recommended) seç
4. "Add Miniconda3 to my PATH" seçeneğini işaretleme
5. Install'a bas, bitir

## Ortamı Oluşturma
Ortamı oluşturmak için aşağıdaki komut terminalde kullanacağız
```bash
conda create -n mini-rag-app python=3.11
```

Ancak fark etmemiz gerek şey, artık terminalde yolun yanında `(base)` kelimesinin çıktığını.

```bash
(base) G:\mini-rag-app>conda create -n mini-rag-app python=3.11
```

İndirmek istenilen kütüphanelere `y` yazarak kabul ederiz.

Son olarak bu ortamı aktifleştirmemiz gerek bu yüzden aşağıdaki komutu kullanıyoruz:
```bash
conda activate mini-rag-app
``` 

Ortamın adını farklı yazarsanız değiştirmeyi unutmayın.

Doğru bir şekilde aktifleştirildiği takdirde `(base)` yerine ortamın adını görmeniz gerekecektir:
```bash
(mini-rag-app) G:\mini-rag-app>
```

# WSL
Biz linux ortamını kullanmak zorundayız ondan dolayı linux işletim sistemini kurmak yerine ki kurarsan daha iyi ancak kurmak istemezsen wsl terminali kullanabiliriz bu yüzden aşağıdkai adımları takip et.

**Gereksinim:** Windows 10 (2004+) veya Windows 11

1. PowerShell'i **Yönetici** olarak aç → `wsl --install`
2. Bilgisayarı **yeniden başlat**
3. **Ubuntu**'yu aç
4. **Kullanıcı adı + şifre** belirle
5. `sudo apt update`


Şimdi wsl terminalini kullanarak ve vs code ile bağlamak için bu adımları takip etmemiz gerek:
1. Ubuntu aç
2. Aşağıdaki komut çalıştır (senin projenin yolunu yaz)
```bash
cd /mnt/g/mini-rag-app
```
3. VS code açmak için aşağıdaki komutu kullan:
```bash
code .
```

Farklı olarak en üstteki çubukta WSL Ubuntu göreceksin

[](rehber_photo\vs_ubuntu.png)


sonra WSL terminalinde Miniconda indirmemiz gerek bu yüzden Miniconda resmi sayfasından linux sürümünün wget komutunu alarak terminalde çalıştırmamız gerek. Örneğin:
```bash
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
```

Modunu değiştirmek için aşağıdaki komut kullanırız:
```bash
chmod +x Miniconda3-latest-Linux-x86_64.sh
```

Sonra da 
```bash
./Miniconda3-latest-Linux-x86_64.sh
```
1. q
2. yes
3. Enter

yazarak indirmesini bekleriz. Sonra path'a eklememi ister misin diye sorar `Yes` yazarak bitiriz

Sonra aşağıdaki komutu yazarız
```bash
bash ~/.profile
```

Şimdi WSL terminalinde (base) görmemiz gerek
```bash
(base) yasirubuntu@DESKTOP-6TD6AR7:~$ 
```

Şimdi yeni ortamı olutşurma zamanı geldi
```bash
conda create -n mini-rag-app python=3.11
```

Yukarıdaki komutu çalıştırdıktan sonra terminali kapatıp yenisini açarız ki projenin bulunduğu klasöre yönlendirsin direkt. Ondan sonra aktifleştiriz ortamı.

```bash
(base) yasirubuntu@DESKTOP-6TD6AR7:/mnt/g/mini-rag-app$ conda activate mini-rag-app
(mini-rag-app) yasirubuntu@DESKTOP-6TD6AR7:/mnt/g/mini-rag-app$ 
```

Böyle bir hata ile karşılaşırsan eğer:
```bash
EnvironmentNameNotFound: Could not find conda environment: mini-rag-app
You can list all discoverable environments with `conda info -- envs`.
```

Çözümü kolay. Önce şunu terminalde yaz:
```bash
conda info -- envs
```

Çıkan Sonuç:
```bash

# conda environments:
#
# * -> active
# + -> frozen
base                     /home/yasirubuntu/miniconda3
                     *   /home/yasirubuntu/miniconda3/envs/mini-rag-app
```

fark edeceğiz ki mini-rag-app ortamına isim vermemişiz ondan dolayı bu şekilde aktifleştireceğiz

```bash
conda activate /home/yasirubuntu/miniconda3/envs/mini-rag-app
```

Daha fazla sorun varsa aşağıdaki videoyu izleyerek kurabilirsiniz
[](https://youtu.be/IL7Jd9rjgrM?si=r_e0-M5hq2tSFI4h)

# VS Code İşlemleri
Arık projenin yapısını VS Code'dan kurmaya başlayacağız.

Öncelikle yeni bir branch oluşturun

[](rehber_photo\branch_olustur.png)

main'e tıklarayak yeni branch oluşturalım, ben `tut-001` adını vereceğim

hata verirse önce normal push yapın ondan sonra yeni branch oluşturun

Aşağıdaki linkte github'a ait yaygın bir project. biz python .gitignore dosyasını kopyalayıp projemize yapıştıralım

[](https://github.com/github/gitignore)

## LICANSE Dosyası
yapay zeka araçlarını kullanrak kendine bir lisans dosyası oluştur oraya yapıştır. ben apache lisansını kullandım ve projene `LICENSE` adı alan dosya oluştur ve içine yapıştır.

## Commit
Her düzeltmeden sonra commit etmeyi unutma github depon düzenli olsun diye

## README.md Dosyası

README, projeyi ilk kez açan kişinin kapısıdır. Sadece proje adı yetmez — okuyan biri sana sormadan projeyi ayağa kaldırabilmeli.

**Kendini şu kişinin yerine koy:** Konuya hiç hakim olmayan bir yazılımcı repoyu clone'ladı, şimdi ne yapacağını bilmiyor.

README'de mutlaka olması gerekenler:

### Gereksinimler (Prerequisites)
Sistemde ne kurulu olmalı, net yaz:
- Python sürümü (ör. **3.11**)
- Miniconda / Git
- WSL (Linux ortamı kullanıyorsan)
- OpenAI API key (ileride lazım olacak)

### Kurulum Adımları
Adım adım rehber ver:
1. Repoyu clone et
2. Miniconda ortamı oluştur → `conda create -n mini-rag-app python=3.11`
3. Ortamı aktifleştir → `conda activate mini-rag-app`
4. Bağımlılıkları kur (ileride `requirements.txt` veya `pyproject.toml` eklenecek)

### Commit
Her değişlikten sonra commit etmeyi unutma

# FastAPI

FastAPI, Python ile web uygulamaları geliştirmek için kullanılan en popüler web framework'lerinden biridir. Mimari yapısı sayesinde yazılımcıyı belirli bir standartta kod yazmaya zorlar, bu da kodun daha düzenli ve sürdürülebilir olmasını sağlar.

FastAPI ile birlikte web sunucusu olarak uvicorn kullanılması gerek. FastAPI uygulamanın kendisini (framework) oluştururken, uvicorn bu uygulamanın belirli bir port üzerinden yayına alınmasını ve istekleri karşılamasını sağlar.

## Gereksinimlerie yazmak
Bu yüzden biz `requirements.txt` dosyasına bunları yazacağız:

```txt
fastapi
uvicorn[standard]

```

requirements.txt dosyasının son satırı boş bırakılması önerilir çünkü yeni bir ekleme yaptığında bırakılmazsa enter olarak tıklandığında bu satırda bir değişiklik yapıldğını kayıt edilcek.

Ama bu şekilde yazmak profisyonel bir iş olmadığını gösteriyor. her zaman kütüphanenin yanında hangi versiyon kullandığını yazman önerilir.

Bir kütüphanenin son verisyonunu öğrenmek için google'e pypi yazmak yeterli örneğin:
```txt
fastapi pypi
```

Bir de python-multipart paketi, projenin ilerleyen aşamalarında ihtiyaç duyulacak dosya yükleme (file upload) işlemleri için gerekli o yüzden onu da requirements.txt dosyasına yazalım.

Yeni dosyamız bu şekilde olur

```txt
fastapi==0.136.3
uvicorn[standard]==0.48.0
python-multipart==0.0.29

```

### Gereksinimleri İndirmek
WSL Terminali kullanacağız fakat uzun başlığı bazılarımızı rahatsız edecek ondan dolayı bu aşağıdaki komutu kullanarak aynı satırda başlamayacak. Arık yeni satır olarak yazmaya başlayacak:

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$"
```

Ortam aktif olduğunundan emin ol sonra requiremenets.txt dosyasına yazdığımız kütüphaneleri indirmek için aşağıdaki komutu çalıştır:

```bash
pip install -r requirements.txt
```

### Commit
Her zaman commit atmayı unutmayınnnn.

# assets Klasörü
Ben onu ihtiyaç duydum medyaları oraya kayıedecğim ancak githuba atılmasını istemiyorum bu yüzden boş bir dosya oluşturup adını `.gitkeep` verdiğimde githuba atılmaz


# .env Dosyası
## Ne işe yarar?
API key, uygulama adı, sürüm gibi ayarları kodun içine yazmak yerine .env dosyasında tutarsın.

### Neden?

- Local / production / farklı geliştiriciler — her ortamın kendi değerleri olabilir
- Güvenlik — API key gibi gizli bilgiler repoya gitmemeli → .gitignore'a .env ekle

## .env.example ne?
Şablon dosya. Hangi değişkenler lazım gösterir, gerçek key'leri içermez. Repoya gider.

## Akış:

1. .env.example → .env olarak kopyala
2. .env içine kendi değerlerini yaz (ör. OPENAI_API_KEY=...)
3. README'de bu adımı anlat — klonlayan biri sormadan kurabilsin

Unutma: .env = senin gizli dosyan (GitHub'a asla). .env.example = herkese açık şablon.


# Yeni branch
bu sefer `new branch from tut-001` seçeneğini seçerek yeni branch oluşturalım

# main.py Dosyası
İlk kod dosyamız olarak `main.py` dosyamızı oluşturalım

Normal yazdığımız bir fonkisyon düşünün, onu dışarıdan milletin erişmesini istiyorum bu yüzden biz fastapi kullanacağız


```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/welcome")
def welcome():
    return {"message": "Welcome to mini-rag"}
```

Yukarıdaki metni yazdıktan sonra biz bir welcome fonkiyonu yazmış oluyoruz ve onu çalıştırmak için terminalde `python main.py` yazmıyoruz artık. Biz uvicorn kütüphanesini indirdiğimizi hatırlayalım. ondan dolayı aşağıdaki komutu çalıştıralım
```bash
uvicorn main:app
```

Verdiği linki alıp tarayıcıda çalıştıralım ancak linkten sonra `/welcome` eklemeyi unutmayalım

```txt
http://127.0.0.1:8000
```


Otomatik API dokümantasyonu:
```bash
http://127.0.0.1:8000/docs
```

Biz genelde tarayıcı kullanmayı pek sevmeyiz bu yüzden `postman` kullanıyoruz.

indirin kurun kolay zor değil ve başlayalım:

# Postman

Yeni collection oluştur
adını `mini-rag-app` yap

Değişkenlere yeni bri değişken ekle ve adı `api` yap değeri ise, bizim aldığımız link olsun yani `http://127.0.0.1:8000`

Yeni bir request oluştur ve url yerine şunu yaz `{{api}}/welcome` böylece aşağıdaki sonucu göreceksin
```json
{
    "message": "Welcome to mini-rag"
}
```


## Uvicorn Komutunu Optimize Etme

### --reload (otomatik yenileme)
Kodda değişiklik yaptığında sunucuyu kapatıp tekrar açmana gerek kalmaz. Uvicorn değişikliği algılar ve kendini yeniden başlatır.

```bash
uvicorn main:app --reload
```

### --host ve --port (dış erişim + port)
Varsayılan olarak sunucu sadece senin bilgisayarından (`127.0.0.1`) erişilebilir. Dışarıdan (aynı ağdaki başka cihaz veya WSL dışı) erişim için:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

| Parametre | Ne işe yarar? |
|-----------|---------------|
| `--reload` | Kod değişince otomatik yeniden başlat |
| `--host 0.0.0.0` | Tüm ağ arayüzlerinden erişime aç |
| `--port 5000` | Portu 8000 yerine 5000 yap |

Postman'deki `api` değişkenini de buna göre güncelle:
```txt
http://127.0.0.1:5000
```

### Postman ile test
1. Collection'daki request'i aç (`{{api}}/welcome`)
2. **Send**'e bas
3. Aynı JSON cevabını görmelisin

### Postman Collection'ı paylaşmak
Collection'ı export et → projeye ekle → README'de "Postman ile test" diye belirt. Başka biri import edip direkt deneyebilir.

### Commit
Her şey çalışıyorsa commit atmayı unutma.

**Sonraki video:** Route'ları daha gelişmiş bir yapıda (ayrı dosyalar / klasörler) oluşturacağız.

# Routes
main.py dosyası olabildiğince basit olması gerek bundan dolayı biz genelde route'ları ayrı bir dosyada tutuyoruz.

`routes` diye bir klasör oluşturup içinde route'larımızı yazacağız.

## __init__.py

Klasör içinde birden fazla `.py` dosyası olduğunda Python'un o dizini **modül / paket** olarak tanıması için `__init__.py` dosyası eklenir.

```
routes/
├── __init__.py
└── ...
```

**İçerik:** Şimdilik **boş bırakman yeterli**. Python dizini paket olarak görür.

**Neden?** `routes` klasörünü düzenli ve kurallara uygun tutmak için best practice. İleride bu dosyaya ortak import'lar da eklenebilir.

**Yapman gereken:**
1. `routes` klasörünü oluştur
2. İçine boş bir `__init__.py` dosyası ekle


## Base.py
default olan routeleri base dosyasında tanımlamak için base.py dosyasını oluşturduk

### (/) url
boş bir url olarak tanımlamamız gerek, bu default ilk açıldığında çalışıcaktık. test eden kişi örneğin buna istek attığında eğer bir dönüş gelmezse bu sunucu çalışmıyormuş veya bir sorunun olduğunu anlamasına yardımcı olucaktır

```py
from fastapi import FastAPI, APIRouter

base_router = APIRouter()


@base_router.get("/")
def welcome():
    return {"message": "Welcome to mini-rag"}
```

Bu şekilde yazdıktan sonra main.py dosyasında base dosyasındaki routeleri çalıştır dememiz gerek bu yüzden bu şekilde yapmamız gerek:

APIRouter güzel özelliklerinden biri olan da prefix yani bazen tüm urllarda route isiminden önce bir kelime bir şey yazılması istenir ondan dolayı bunu kullanıyoruz. önrğin ben bu şekilde yapmak isityorum

```py
base_router = APIRouter(
    prefix="/api/v1",
)
```

Artık postman içinde sadece `{{api}}/` yazmak yeterli olmaz. bu şekilde yazılması gerek `{{api}}/api/v1/`

Bazen de etiket eklemek faydalı olur önreğin bu tüm routeleri machine learning etiketin altında olabilir vs. bu yüzden bu şekilde yapabilirim

```py
base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"],
)
```

Şimdi örnek olarak .env dosyasında yazdığımız değişkenleri kullanıcıya yazdıralım

Bunu yapmak için `python-dotenv` kütüphanesini kullanacağız bu yüzden önce requirements.txt dosyasına yazalım ondan sonra indirip kullanalım

terminalde ctrl c ile durdurup tekrar install edelim

base.py dosyasına dönelim ve önce onu çağralım

sonra bizim dosya adımızı yazalım yani .env ancak biz tüm routelerden erişmek istediğimiz için onu main.py dosyasında yazmak daha mantıklı olucaktır aynı zamanda biz onu tüm routelerden erişmek istediğimiz için örneğin from routes import base satırından önce yazmamız gerek.

Sonra base dosyasında örneğin app name istiyoruz hemen os kütüphanesini kullanarak ona erişebiliriz artık.

fonkisyon sadece def olarak tanımlamayıp yanında async eklersek eş zamanlı çalışabilir hale getirebiliriz