#!/bin/bash
# Monta o projeto do Xcode (aventura/ios/ios/App). Roda no Mac da nuvem. Uso: bash montar.sh [teste|loja]
set -e; cd "$(dirname "$0")"; npm install --no-audit --no-fund
rm -rf www ios; cp -r ../apk/www www
[ "$1" = loja ] && cp -r ../jogo www/jogo          # cópia para abrir sem internet
[ "$1" = teste ] && python3 teste/injeta.py www/index.html
npx cap add ios --packagemanager SPM
A=ios/App/App; P=$A/Info.plist; pb(){ /usr/libexec/PlistBuddy -c "$1" $P; }
for k in UISupportedInterfaceOrientations 'UISupportedInterfaceOrientations~ipad'; do pb "Delete :$k" || true; pb "Add :$k array"; pb "Add :$k:0 string UIInterfaceOrientationLandscapeRight"; pb "Add :$k:1 string UIInterfaceOrientationLandscapeLeft"; done
pb 'Add :UIRequiresFullScreen bool true'; pb 'Add :UIStatusBarHidden bool true'; pb 'Add :ITSAppUsesNonExemptEncryption bool false'; pb 'Set :CFBundleDevelopmentRegion pt-BR'
cp recursos/icone-1024.png "$A/Assets.xcassets/AppIcon.appiconset/AppIcon-512@2x.png"
for f in $A/Assets.xcassets/Splash.imageset/*.png; do cp recursos/abertura.png "$f"; done
# tela própria: não apaga a tela e não deixa o arrastar da borda atrapalhar o direcional
cat >> $A/AppDelegate.swift <<'S'

@objc(JogoViewController) class JogoViewController: CAPBridgeViewController {
    override var prefersHomeIndicatorAutoHidden: Bool { false }
    override var preferredScreenEdgesDeferringSystemGestures: UIRectEdge { .all }
    override var prefersStatusBarHidden: Bool { true }
    override func capacitorDidLoad() { UIApplication.shared.isIdleTimerDisabled = true }
}
S
sed -i '' 's/customClass="CAPBridgeViewController" customModule="Capacitor"/customClass="JogoViewController"/' $A/Base.lproj/Main.storyboard; grep -q JogoViewController $A/Base.lproj/Main.storyboard
npx cap sync ios
