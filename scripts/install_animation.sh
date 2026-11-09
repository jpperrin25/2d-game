
#!/usr/bin/env bash
set -Eeuo pipefail

# ==========================================
# METROIDVANIA - ANIMATION INSTALLER
# Version 1.2
# ==========================================

usage() {
    echo "Utilisation :"
    echo "./scripts/install_animation.sh ARCHIVE.zip ANIMATION NOMBRE"
    echo
    echo "Exemple :"
    echo "./scripts/install_animation.sh ~/Downloads/player_fall.zip fall 8"
}

if [[ $# -ne 3 && $# -ne 4 ]]; then
    usage
    exit 1
fi

ZIP="${1/#\~/$HOME}"
ANIMATION="$2"
COUNT="$3"
REPLACE="${4:-}"

if [[ ! -f "$ZIP" ]]; then
    echo "ERREUR : archive introuvable : $ZIP"
    exit 1
fi

if [[ ! "$ANIMATION" =~ ^[a-z][a-z0-9_]*$ ]]; then
    echo "ERREUR : nom d'animation invalide."
    exit 1
fi

if [[ ! "$COUNT" =~ ^[1-9][0-9]*$ ]]; then
    echo "ERREUR : nombre de frames invalide."
    exit 1
fi

if [[ -n "$REPLACE" && "$REPLACE" != "--replace" ]]; then
    echo "ERREUR : option inconnue."
    exit 1
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

PLAYER="$PROJECT_ROOT/assets/sprites/player"
TARGET="$PLAYER/normal/$ANIMATION"
PREVIEW="$PLAYER/preview"

python3 -c "from PIL import Image" 2>/dev/null || {
    echo "Pillow manquant : sudo apt install python3-pil"
    exit 1
}

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

mkdir -p "$TMP/staging"

echo "================================"
echo " INSTALLATION : $ANIMATION"
echo "================================"

# 1. Extraction contrôlée et aplatissement des dossiers ZIP
python3 - "$ZIP" "$TMP/staging" "$ANIMATION" "$COUNT" <<'PY'
import sys
import zipfile
from pathlib import Path, PurePosixPath

archive, destination, animation, count = sys.argv[1:]
destination = Path(destination)
count = int(count)

expected = {
    f"player_{animation}_{i:02d}.png"
    for i in range(1, count + 1)
}

try:
    with zipfile.ZipFile(archive) as z:
        pngs = [
            item for item in z.infolist()
            if not item.is_dir()
            and PurePosixPath(item.filename).suffix.lower() == ".png"
        ]

        if len(pngs) != count:
            raise ValueError(
                f"{len(pngs)} PNG trouvés, {count} attendus."
            )

        seen = set()

        for item in pngs:
            name = PurePosixPath(item.filename).name

            if name in seen:
                raise ValueError(f"Doublon : {name}")

            if name not in expected:
                raise ValueError(f"Nom incorrect : {name}")

            seen.add(name)
            (destination / name).write_bytes(z.read(item))

        missing = expected - seen

        if missing:
            raise ValueError(f"Frames manquantes : {sorted(missing)}")

except zipfile.BadZipFile:
    raise ValueError("Archive ZIP invalide.")

print("Extraction : OK")
PY

# 2. Validation technique
python3 - "$TMP/staging" "$ANIMATION" "$COUNT" <<'PY'
import sys
from pathlib import Path
from PIL import Image

folder = Path(sys.argv[1])
animation = sys.argv[2]
count = int(sys.argv[3])

for i in range(1, count + 1):
    name = f"player_{animation}_{i:02d}.png"
    path = folder / name

    with Image.open(path) as image:
        image.load()

        if image.size != (64, 64):
            raise SystemExit(f"ECHEC : dimensions incorrectes : {name}")

        if image.mode != "RGBA":
            raise SystemExit(f"ECHEC : mode incorrect : {name}")

        if image.format != "PNG":
            raise SystemExit(f"ECHEC : format incorrect : {name}")

    print(f"OK : {name} | 64x64 | RGBA")

print(f"VALIDATION : {count}/{count} OK")
PY

# 3. Protection des animations existantes
if [[ -d "$TARGET" ]] && find "$TARGET" -maxdepth 1 \
    -type f -name "player_${ANIMATION}_*.png" \
    -print -quit | grep -q .; then

    if [[ "$REPLACE" != "--replace" ]]; then
        echo "STOP : animation déjà présente."
        echo "Aucun fichier existant modifié."
        echo "Utilise --replace uniquement pour remplacer volontairement."
        exit 3
    fi
fi

mkdir -p "$TARGET" "$PREVIEW"

# 4. Sauvegarde avant remplacement
if [[ "$REPLACE" == "--replace" ]]; then
    BACKUP="$PLAYER/${ANIMATION}_backup_$(date +%Y%m%d_%H%M%S)"
    mkdir -p "$BACKUP"

    find "$TARGET" -maxdepth 1 \
        -type f -name "player_${ANIMATION}_*.png" \
        -exec mv -t "$BACKUP" -- {} +

    echo "Sauvegarde : $BACKUP"
fi

# 5. Installation
cp "$TMP/staging"/player_"$ANIMATION"_*.png "$TARGET"/

# 6. Création du GIF
python3 - "$TARGET" "$PREVIEW" "$ANIMATION" "$COUNT" <<'PY'
import sys
from pathlib import Path
from PIL import Image

source = Path(sys.argv[1])
preview = Path(sys.argv[2])
animation = sys.argv[3]
count = int(sys.argv[4])

frames = []

for i in range(1, count + 1):
    path = source / f"player_{animation}_{i:02d}.png"

    with Image.open(path) as image:
        image.load()

        if image.size != (64, 64) or image.mode != "RGBA":
            raise SystemExit(f"ERREUR après installation : {path.name}")

        frames.append(
            image.resize((256, 256), Image.Resampling.NEAREST)
        )

output = preview / f"{animation}-animation.gif"

frames[0].save(
    output,
    save_all=True,
    append_images=frames[1:],
    duration=110,
    loop=0,
    disposal=2
)

print(f"GIF créé : {output}")
PY

echo
echo "================================"
echo " INSTALLATION TERMINEE"
echo "================================"
echo "Sprites : $TARGET"
echo "Preview : $PREVIEW/${ANIMATION}-animation.gif"
echo "Frames  : $COUNT"
echo "Format  : 64x64 RGBA"

