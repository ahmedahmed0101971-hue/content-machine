#!/usr/bin/env bash
# Removes the program only. Your videos and settings in ~/BenefitMath stay.
set -u
"$HOME/.local/bin/benefit-math-studio" stop 2>/dev/null || true
rm -rf "$HOME/.local/share/benefit-math-studio" "$HOME/.local/bin/benefit-math-studio" \
       "$HOME/.local/share/applications/benefit-math-studio.desktop"
DESKTOP_DIR="$(xdg-user-dir DESKTOP 2>/dev/null || echo "$HOME/Desktop")"
rm -f "$DESKTOP_DIR/benefit-math-studio.desktop"
echo "اتشال البرنامج. ملفاتك لسه موجودة في ~/BenefitMath (امسحها بإيدك لو عايز)."
