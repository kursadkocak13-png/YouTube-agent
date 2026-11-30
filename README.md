# Kronik ayar - YouTube Shorts üretim sistemi

@kronikayar kanalı için tarih Shorts'larını baştan sona kodla üreten sistem. Ücretli hiçbir
servis kullanılmaz; her şey açık kaynak modellerle, CPU üzerinde çalışır.

## Bir bölüm nasıl üretilir

```
bash setup.sh                                   # bir kez: modeller ve ortamlar (~8 GB)
REF=ses_ornegi.wav MOOD=epic bash make_episode.sh episodes/orhan_gazi
```

`episodes/<bölüm>/` klasöründe üç dosya olur:

| Dosya | İçerik |
|---|---|
| `metin.txt` | Seslendirme metni, satır başına bir cümle. Satır sonuna `\|0.6` yazılırsa önündeki boşluk 0,6 sn olur |
| `prompts.json` | Her sahnenin görsel tarifi (`name`, `seed`, `prompt`) |
| `episode.py` | Hangi cümlede hangi sahne, kamera hareketi, ekran yazıları; harita gereken cümlede `map` |

`MOOD`: `epic` (savaş, fetih), `somber` (ölüm, sürgün), `warm` (kuruluş, kültür).

## Akış

1. **Ses** - `clone_tts.py`: Chatterbox Multilingual (MIT) ile klon sesle seslendirme. Her cümle
   Whisper ile yazıya dökülüp metinle karşılaştırılır, hatalı çıkan yeniden üretilir.
2. **Ses temizliği** - `dfn.py` (DeepFilterNet), `master_voice.sh` (tok tını, de-esser, -15 LUFS),
   `tighten.py` (sessizlikleri kısaltır).
   Kendi kaydın için: `voice_edit.py` tekrar edilen yerleri çıkarır ve temizler.
3. **Senkron** - `align_words.py`: her kelimenin söylendiği an; altyazı kelime kelime yanar.
4. **Görseller** - `gen_images.py`: SDXL + SDXL-Lightning (OpenRAIL++, ticari kullanıma açık),
   yağlı boya tarzı tarihi illüstrasyon, 768x1344.
5. **Hareket** - `stills2frames.py`: yavaş sinematik yaklaşma/kayma; `map_anim.py`: yalnızca rota ve
   sınır anlatılan cümlelerde harita animasyonu.
6. **Müzik** - `music_gen.py`: kodla bestelenen Hicaz makamında fon müziği (yaylı, ney, bendir);
   anlatım sırasında otomatik kısılır (sidechain).
7. **Kurgu** - `compose3d.py`: başlıklar, altyazı, müzik karışımı; `watermark.py`: sol üst filigran.

`pipeline/3d/` (Three.js) ve `pipeline/blender/` (Blender Cycles) 3D sahneler içindir; ayrıntılı 3D
gereken yerlerde kullanılır. `episodes/arsiv/` yayınlanan bölümlerin başlık/açıklama notlarıdır.

## Kurallar

- Ücretli servis yok. Yazı görselin içine çizdirilmez, kodla eklenir.
- Görseller her bölümde dönem hatası (modern bina vb.) için kontrol edilir, hatalı olan yeniden üretilir.
- Klon ses kullanılan videolarda YouTube'da "Değiştirilmiş veya yapay içerik" işaretlenir.
- Ses örnekleri, modeller ve videolar depoya konmaz (`.gitignore`).
- Anlatım tarzı: `voice.md`.
