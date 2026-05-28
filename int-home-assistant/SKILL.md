# Home Assistant Control Skill

Control Home Assistant devices via natural language commands from Telegram or any chat surface.

## /home Command
When the user sends `/home`, immediately send a Telegram inline button panel:
```
message: "🏠 Quick Controls"
buttons:
  Row 1: ☀️ Morning (ha_scene_good_morning) | 💼 Working (ha_scene_working) | 🎬 Movie (ha_scene_movie_night)
  Row 2: 🌙 Bedtime (ha_scene_bedtime) | 🚪 Away (ha_scene_away) | 😴 Good Night (ha_scene_good_night)
  Row 3: 💡 Kitchen On (ha_light_kitchen_on) | 💡 Kitchen Off (ha_light_kitchen_off)
  Row 4: 💡 All Lights Off (ha_lights_all_off) | 🌡️ Status (ha_status)
```

## Callback Handling
When a button is tapped (callback_data received):
- `ha_scene_*` → call scene.turn_on with matching scene entity
- `ha_light_kitchen_on` → turn on kitchen_main_lights + kitchen_sink_pendants at 255
- `ha_light_kitchen_off` → turn off kitchen_main_lights + kitchen_sink_pendants
- `ha_lights_all_off` → turn off ALL lights
- `ha_status` → read climate sensors, humidity, outdoor temp, and report back

## Setup
- HA URL: `http://homeassistant.local:8123` (or `192.168.1.36`)
- Token: `$HA_TOKEN` environment variable
- All API calls use REST or WebSocket

## Quick Reference

### Lights
```bash
# Turn on/off
curl -s -X POST http://homeassistant.local:8123/api/services/light/turn_on \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "light.ENTITY", "brightness": 255}'

curl -s -X POST http://homeassistant.local:8123/api/services/light/turn_off \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "light.ENTITY"}'
```

### Climate
```bash
curl -s -X POST http://homeassistant.local:8123/api/services/climate/set_temperature \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "climate.ENTITY", "temperature": 68}'
```

### Scenes
```bash
curl -s -X POST http://homeassistant.local:8123/api/services/scene/turn_on \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "scene.SCENE_NAME"}'
```

### Media
```bash
# Play/pause
curl -s -X POST http://homeassistant.local:8123/api/services/media_player/media_play_pause \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "media_player.ENTITY"}'

# Set volume (0-1)
curl -s -X POST http://homeassistant.local:8123/api/services/media_player/volume_set \
  -H "Authorization: Bearer $HA_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "media_player.ENTITY", "volume_level": 0.5}'
```

### Get States
```bash
curl -s http://homeassistant.local:8123/api/states/ENTITY_ID \
  -H "Authorization: Bearer $HA_TOKEN"
```

## Entity Map

### Lights (Lutron Caseta)
| Room | Entity ID | Friendly Name |
|------|-----------|--------------|
| Kitchen | `light.kitchen_main_lights` | Kitchen Main |
| Kitchen | `light.kitchen_sink_pendants` | Kitchen Pendants |
| Kitchen | `light.kitchen_pantry_ceiling` | Pantry |
| Great Room | `light.living_room_main_lights_1` | Great Room 1 |
| Great Room | `light.living_room_main_lights_2` | Great Room 2 |
| Great Room | `light.living_room_main_lights_3` | Great Room 3 |
| Master Bedroom | `light.master_bedroom_main_lights` | Master Bedroom |
| Master Bathroom | `light.master_bathroom_main_lights_1` | Master Bath 1 |
| Master Bathroom | `light.master_bathroom_main_lights_2` | Master Bath 2 |
| Master Bathroom | `light.master_bathroom_vanity_lights` | Master Bath Vanity |
| Ben's Bedroom | `light.bens_bedroom_main_lights` | Ben's Room |
| Guest Bedroom | `light.guest_bedroom_main_lights` | Guest Room |
| Kids Bathroom | `light.kids_bathroom_shower_light` | Kids Bath Shower |
| Kids Bathroom | `light.kids_bathroom_vanity_lights` | Kids Bath Vanity |
| Playroom | `light.playroom_main_lights_1` | Playroom 1 |
| Playroom | `light.playroom_main_lights_2` | Playroom 2 |
| Playroom | `light.playroom_accent_lights` | Playroom Accent |
| Front Foyer | `light.front_foyer_main_lights` | Front Foyer |
| Front Living Room | `light.front_living_main_lights` | Front Living |
| Front Porch | `light.front_porch_sconces` | Front Porch |
| Back Entry | `light.back_entry_sconces` | Back Entry |
| Mudroom | `light.mudroom_main_lights` | Mudroom |
| Basement Stairs | `light.basement_stairs_main_lights` | Basement Stairs |
| Basement Stairs | `light.basement_stairs_sconces` | Stairs Sconces |
| Basement | `light.basement_exercise_area_main_lights` | Exercise Area |

### Climate (Carrier Infinity, 3 zones)
| Zone | Entity ID |
|------|-----------|
| Great Room | `climate.living_room_living_room` |
| Master Bedroom | `climate.living_room_master_bedroom` |
| 2nd Floor (Ben) | `climate.living_room_2nd_floor` |

### Scenes
| Scene | Entity ID |
|-------|-----------|
| Good Morning | `scene.good_morning` |
| Working | `scene.working` |
| Movie Night | `scene.movie_night` |
| Bedtime | `scene.bedtime` |
| Away | `scene.away` |
| Good Night | `scene.good_night` |

### Media Players (Sonos + TV)
| Device | Entity ID |
|--------|-----------|
| Kitchen Sonos | `media_player.kitchen` |
| Great Room Sonos | `media_player.living_room` |
| Master Bedroom Sonos | `media_player.master_bedroom` |
| Master Bathroom Sonos | `media_player.bathroom` |
| Patio Sonos | `media_player.patio` |
| Samsung The Frame 65 | `media_player.samsung_the_frame_65` |
| Spotify | `media_player.spotify_mckinneyjs` |

### HVAC Sensors
| Sensor | Entity ID |
|--------|-----------|
| Outdoor Temp | `sensor.living_room_outdoor_temperature` |
| Filter Life | `sensor.living_room_filter_remaining` |
| Humidifier Life | `sensor.living_room_humidifier_remaining` |
| Indoor Humidity | `sensor.living_room_living_room_humidity` |
| Airflow | `sensor.living_room_airflow` |

## Natural Language Mapping

When the user says → do this:

- "turn on kitchen lights" → `light.turn_on` kitchen_main_lights + kitchen_sink_pendants
- "dim the living room" → `light.turn_on` living_room_main_lights_1/2/3, brightness 50
- "lights off" → `light.turn_off` all lights
- "set temp to 70" → `climate.set_temperature` all 3 zones to 70
- "bedtime" → `scene.turn_on` scene.bedtime
- "movie mode" → `scene.turn_on` scene.movie_night
- "I'm leaving" → `scene.turn_on` scene.away
- "play music in kitchen" → media_player services on media_player.kitchen
- "pause" → `media_player.media_pause` on active players
- "what's the temperature" → read climate + outdoor sensor states
- "what's the humidity" → read humidity sensor
