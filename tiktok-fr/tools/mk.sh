#!/bin/bash
# Usage: tools/mk.sh <series-dir-name> <project-name>   (new-engine episodes 5..11)
set -e; R=/home/user/my-first-project; S=$R/series/$1; D=$R/tiktok-fr/$2
mkdir -p $D/episode $D/voice/audio $D/sound
cp $S/episode/*.js $S/episode/*.png $S/episode/index.html $D/episode/
rm -f $D/episode/shots-data.js $D/episode/voice-timing.js
cp $R/tiktok-fr/ep11a/voice/{build,fetch,order,shotsdata,timing}.py $D/voice/
cp $S/sound/{music,sfx}.py $D/sound/
cp $R/tiktok-fr/fr-core.js $D/episode/
sed -i 's#<script src="shots-data.js">#<script src="../../fr-dict.js"></script><script src="fr-core.js"></script><script src="shots-data.js">#' $D/episode/index.html
grep -q fr-dict $D/episode/index.html || { echo "index inject failed"; exit 1; }
sed -i 's/top:250px;width:960px/top:300px;width:960px/; s/top:56px;text-align/top:120px;text-align/; s/top:\${250+540\*sc+30}px/top:${300+540*sc+28}px/; s/#vtag{position:absolute;/#vtag{display:none;position:absolute;/' $D/episode/vert.js
sed -i "s/name':f'tt-fr-ep11a-/name':f'tt-fr-$2-/" $D/voice/order.py
cp $R/series/ep11-zhara/episode/render-short.js $D/episode/
echo made $D
