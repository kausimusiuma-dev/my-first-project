#!/bin/bash
cd /home/user/my-first-project/tiktok-fr
fin(){ tools/finish.sh "$1" "$2" > "$1/finish.log" 2>&1; echo "$1: $(tail -2 $1/finish.log | tr '\n' ' ')"; }
fin ep05a 'CHAUFFAGE COUPÉ<small>Par -45°, que faire ?</small>' & fin ep05b 'LE FOUR OUVERT ?<small>Pour se chauffer…</small>' & fin ep06a 'PANNE D’UNE SEMAINE<small>Que faire en premier ?</small>' & wait
fin ep06b 'UN GÉNÉRATEUR<small>Dans l’appartement ?</small>' & fin ep07a 'TU TOMBES SOUS LA GLACE<small>De quel côté sortir ?</small>' & fin ep07b 'LA GLACE TIENT ?<small>Le piège des pêcheurs</small>' & wait
fin ep08a 'SOUS L’AVALANCHE<small>Où est le haut ?</small>' & fin ep08b 'AMI SOUS LA NEIGE<small>Combien de temps ?</small>' & fin ep09a 'PERDU EN FORÊT<small>Le premier réflexe</small>' & wait
fin ep09b 'LA MOUSSE = NORD ?<small>Vrai ou faux</small>' & fin ep10a 'ORAGE SANS ABRI<small>La position secrète</small>' & wait
