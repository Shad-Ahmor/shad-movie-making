# Raw Footage & Topic-Matched Visual Reference Index

**Mandatory Rule:** Never draw generic/off-topic backgrounds (e.g., modern cities or cars in historical/Islamic stories). Every spoken cue MUST select its background & transparent prop from `~/.gemini/config/skills/puppet-motion-studio/assets/raw_footage/` (and `assets/images/`) using `topic_visual_map.json`:

| Topic Folder | Visual Assets Included | Spoken Keywords | Style & Safed Noor Rule |
| :--- | :--- | :--- | :--- |
| `01_kaaba_makkah/` | `kaaba_night_glow.jpg`, `sacred_arch_lantern.jpg`, `bg_blueprint_grid.jpg` | `Kaaba`, `Baitullah`, `Hajr-e-Aswad`, `Qibla` | `T24` / `T23` real Kaaba backdrop; never generic blocks |
| `02_flood_ark/` | `bg_deep_ocean_storm.jpg`, `prop_wooden_ship.png`, `mountain_wilderness_mist.jpg` | `kashti`, `toofan`, `paani`, `sailab`, `pahaad`, `lehrein` | Storm ocean + wooden ark prop; `Safed Noor` if Nuh (AS) named |
| `03_desert_prophets/` | `desert_dunes_sunset.jpg`, `emerald_paradise_oasis.jpg`, `prop_camel_caravan.png`, `prop_palm_tree.png`, `prop_white_dove.png` | `Makkah`, `ghaati`, `registaan`, `Safa`, `Marwa`, `Zamzam`, `Jurhum`, `parinde` | Desert dunes / oasis spring + caravan/palm/dove props |
| `04_idols_ruins/` | `bg_ruins_ancient_pillars.jpg`, `bg_fire_embers_inferno.jpg`, `prop_idol_monolith.png`, `prop_chiseled_rock.png` | `Wadd`, `Suwa`, `Yaghuth`, `Ya'uq`, `Nasr`, `but`, `aag`, `Aad`, `Samood` | Ancient ruins / embers + carved monolith / broken stone props |
| `05_quran_evidence/` | `ancient_scroll_parchment.jpg`, `prop_quran_open_glow.png`, `bg_starry_milkyway_night.jpg` | `Quran`, `Bukhari`, `riwaayat`, `sooraj`, `chaand`, `sitaare` | Parchment / starry night + open Quran glow + `T22` typography |
| `06_noor_veils/` | `noor_prophet_veil_white.png`, `noor_family_halo_white.png` | Any `Nabi`, `Paigambar`, `Prophet`, `Wife`, `Ahl al-Bayt` | **MANDATORY** pure white `Safed Noor` (`#FFFFFF`), zero human face/body |
