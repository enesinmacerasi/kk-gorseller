#!/bin/bash
# Arka plan müziği (Enes seçti, 19 Aralık): "My Little Prince" – Michael Ramir C., Mixkit Stock Music Free License.
# Müzik dosyası tek başına dağıtılamadığı için depoya konmaz; her çalışmada indirilir.
curl -sfL -m 60 -A "Mozilla/5.0" -o "$(cd "$(dirname "$0")" && pwd)/muzik_akustik.mp3" https://assets.mixkit.co/music/815/815.mp3 && echo "müzik hazır"
