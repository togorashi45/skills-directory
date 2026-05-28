#!/bin/bash
# Home Assistant CLI helper
# Usage: ha.sh <action> <args>
# Examples:
#   ha.sh light on kitchen_main_lights 200
#   ha.sh light off kitchen_main_lights
#   ha.sh climate set living_room_living_room 68
#   ha.sh scene bedtime
#   ha.sh media play kitchen
#   ha.sh media pause kitchen
#   ha.sh media volume kitchen 0.5
#   ha.sh state media_player.kitchen
#   ha.sh states light

HA_URL="http://homeassistant.local:8123"
AUTH="Authorization: Bearer $HA_TOKEN"
CT="Content-Type: application/json"

case "$1" in
  light)
    case "$2" in
      on)
        BRIGHTNESS=${4:-255}
        curl -s -X POST "$HA_URL/api/services/light/turn_on" -H "$AUTH" -H "$CT" \
          -d "{\"entity_id\": \"light.$3\", \"brightness\": $BRIGHTNESS}"
        ;;
      off)
        curl -s -X POST "$HA_URL/api/services/light/turn_off" -H "$AUTH" -H "$CT" \
          -d "{\"entity_id\": \"light.$3\"}"
        ;;
    esac
    ;;
  climate)
    curl -s -X POST "$HA_URL/api/services/climate/set_temperature" -H "$AUTH" -H "$CT" \
      -d "{\"entity_id\": \"climate.$3\", \"temperature\": $4}"
    ;;
  scene)
    curl -s -X POST "$HA_URL/api/services/scene/turn_on" -H "$AUTH" -H "$CT" \
      -d "{\"entity_id\": \"scene.$2\"}"
    ;;
  media)
    case "$2" in
      play)
        curl -s -X POST "$HA_URL/api/services/media_player/media_play" -H "$AUTH" -H "$CT" \
          -d "{\"entity_id\": \"media_player.$3\"}"
        ;;
      pause)
        curl -s -X POST "$HA_URL/api/services/media_player/media_pause" -H "$AUTH" -H "$CT" \
          -d "{\"entity_id\": \"media_player.$3\"}"
        ;;
      volume)
        curl -s -X POST "$HA_URL/api/services/media_player/volume_set" -H "$AUTH" -H "$CT" \
          -d "{\"entity_id\": \"media_player.$3\", \"volume_level\": $4}"
        ;;
      next)
        curl -s -X POST "$HA_URL/api/services/media_player/media_next_track" -H "$AUTH" -H "$CT" \
          -d "{\"entity_id\": \"media_player.$3\"}"
        ;;
    esac
    ;;
  state)
    curl -s "$HA_URL/api/states/$2" -H "$AUTH" | python3 -m json.tool
    ;;
  states)
    curl -s "$HA_URL/api/states" -H "$AUTH" | python3 -c "
import json,sys
states=json.load(sys.stdin)
for s in sorted(states, key=lambda x:x['entity_id']):
    if s['entity_id'].startswith('$2'):
        print(f\"{s['state']:12} {s['entity_id']:55} {s['attributes'].get('friendly_name','')}\")"
    ;;
  *)
    echo "Usage: ha.sh <light|climate|scene|media|state|states> <args>"
    ;;
esac
