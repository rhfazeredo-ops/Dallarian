#!/usr/bin/env bash
# Baixa um repositório da biblioteca na versão conferida (22/12/2026), fora do projeto. Uso: bash biblioteca/baixar.sh <nome> [pasta]   (sem nome = lista)
set -euo pipefail
LISTA="
jolt jrouwe/JoltPhysics 693704bfebb6cbd5a127cb491360bdc9d54b0a20
terrain3d TokisanGames/Terrain3D ea9067bfcecf8f91d2db0cf96697b4ff7010f5a7
effekseer effekseer/Effekseer b5700082b49bc5f919610880dafddc90211a9a4e
effekseer-web effekseer/EffekseerForWebGL accb827e32e60d3986fe9924237ebe81d98b55f0
voxel Zylann/godot_voxel 5c13111d4589f0a2b0ea7fb07837776ab714230b
recast recastnavigation/recastnavigation 9f4ce64458dfae86e1239c525ddc219c4e9e06f1
recast-js isaac-mason/recast-navigation-js 8a2ece9f8b4947fcb328e17c7ac76c41744021b3
material-maker RodZill4/material-maker 8ab66fa760e241a125cfcacf54a204778d349f51
ozz guillaumeblanc/ozz-animation 744eb9d99f606eda849acb0b1204f7a3dc20bca1
meshoptimizer zeux/meshoptimizer 67a14bf4845963b35b67f857234ab3baf62260d9
fastnoise Auburn/FastNoiseLite 785f37a9ad76e283586a379675085f2063ae03f7
bgfx bkaradzic/bgfx 4fec5868d3be2270cd2ed149cde028b15cac4947
humanoit azakhary/humanoit ab8ca9cfab35c1709d89a0311c297e76a0df8811
wicked turanszkij/WickedEngine 7e4507be2424b8c590f52cc344bf897e513d4702
"
[ $# -eq 0 ] && { echo "$LISTA" | awk 'NF{print $1" ("$2")"}'; exit; }
read -r REPO COMMIT < <(echo "$LISTA" | awk -v n="$1" '$1==n{print $2,$3}') || { echo "não está na lista: $1"; exit 1; }
DEST="${2:-$HOME/biblioteca-jogo/$1}"; [ -e "$DEST" ] && { echo "já existe: $DEST"; exit; }
mkdir -p "$DEST"; git -C "$DEST" init -q; git -C "$DEST" remote add origin "https://github.com/$REPO"
git -C "$DEST" fetch -q --depth 1 origin "$COMMIT"; git -C "$DEST" checkout -q FETCH_HEAD; echo "$1 em $DEST"
