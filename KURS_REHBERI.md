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

