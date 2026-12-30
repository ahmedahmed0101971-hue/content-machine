#!/usr/bin/env bash
# Benefit Math Studio — installer for Ubuntu (user level, no root needed except for apt packages).
# Run from the unpacked folder:   bash install.sh
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BASE="$HOME/.local/share/benefit-math-studio"
APP="$BASE/app"
VENV="$BASE/venv"
BIN="$HOME/.local/bin"
DATA="${BM_HOME:-$HOME/BenefitMath}"

say() { printf '\n\033[1;33m==> %s\033[0m\n' "$*"; }

say "1/5  بتأكد من البرامج المطلوبة (python3 · ffmpeg · venv)"
need=()
command -v python3 >/dev/null || need+=(python3)
command -v ffmpeg  >/dev/null || need+=(ffmpeg)
python3 -c "import venv, ensurepip" 2>/dev/null || need+=(python3-venv)
command -v pdftotext >/dev/null || need+=(poppler-utils)
if [ ${#need[@]} -gt 0 ]; then
  echo "هنزّل: ${need[*]}  (هيطلب منك كلمة سر الجهاز بتاعك — دي بتتكتب عندك بس)"
  sudo apt-get update -y
  sudo apt-get install -y "${need[@]}"
fi
python3 - <<'PY'
import sys
if sys.version_info < (3, 10):
    sys.exit("محتاج Python 3.10 أو أحدث. حدّث أوبونتو لـ 22.04 أو أحدث.")
PY

say "2/5  بنسخ البرنامج"
mkdir -p "$BASE" "$BIN" "$DATA"
if [ -d "$APP" ]; then rm -rf "$APP.old"; mv "$APP" "$APP.old"; fi
mkdir -p "$APP"
cp -r "$HERE/machine" "$HERE/assets" "$HERE/requirements.txt" "$APP/"
cp "$HERE/desktop/icon.png" "$BASE/icon.png"
rm -rf "$APP.old"

say "3/5  بجهّز مكتبات بايثون (أول مرة بتاخد كام دقيقة)"
[ -x "$VENV/bin/python" ] || python3 -m venv "$VENV"
"$VENV/bin/python" -m pip install --upgrade pip -q
"$VENV/bin/python" -m pip install -r "$APP/requirements.txt" -q

say "4/5  بعمل أيقونة البرنامج"
cat > "$BIN/benefit-math-studio" <<SH
#!/usr/bin/env bash
# Opens the studio. If it's already running, it just opens the browser page.
export MACHINE_DESKTOP=1
export BM_HOME="$DATA"
if [ "\${1:-}" = "stop" ]; then
  pkill -f "machine desktop" && echo "اتقفل." || echo "مش شغال أصلاً."
  exit 0
fi
if "$VENV/bin/python" -c "import socket,sys; s=socket.socket(); s.settimeout(0.5); sys.exit(0 if s.connect_ex(('127.0.0.1',8090))==0 else 1)"; then
  xdg-open "http://127.0.0.1:8090/studio" >/dev/null 2>&1 &
  exit 0
fi
mkdir -p "$DATA/data"
cd "$APP"
exec "$VENV/bin/python" -m machine desktop "\$@" >>"$DATA/data/studio.log" 2>&1
SH
chmod +x "$BIN/benefit-math-studio"

DESK="$HOME/.local/share/applications/benefit-math-studio.desktop"
mkdir -p "$(dirname "$DESK")"
cat > "$DESK" <<DT
[Desktop Entry]
Type=Application
Name=Benefit Math Studio
Comment=استوديو فيديوهات قناة Benefit Math
Exec=$BIN/benefit-math-studio
Icon=$BASE/icon.png
Terminal=false
Categories=AudioVideo;Video;
StartupNotify=true
Actions=stop;

[Desktop Action stop]
Name=إيقاف البرنامج
Exec=$BIN/benefit-math-studio stop
DT
chmod +x "$DESK"
DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"
if [ -d "$DESKTOP_DIR" ]; then
  cp "$DESK" "$DESKTOP_DIR/"
  chmod +x "$DESKTOP_DIR/benefit-math-studio.desktop"
  gio set "$DESKTOP_DIR/benefit-math-studio.desktop" metadata::trusted true 2>/dev/null || true
fi
update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true

say "5/5  اختبار سريع"
( cd "$APP" && MACHINE_DESKTOP=1 BM_HOME="$DATA" "$VENV/bin/python" -m machine selftest ) && echo "الاختبار تمام ✔"

cat <<MSG

✔ خلصنا. افتح "Benefit Math Studio" من قائمة البرامج أو من سطح المكتب.
  هيفتح في المتصفح على:  http://127.0.0.1:8090
  ملفاتك (الفيديوهات والصور والإعدادات) في:  $DATA
  لإيقاف البرنامج: كليك يمين على الأيقونة ← "إيقاف البرنامج"
MSG
