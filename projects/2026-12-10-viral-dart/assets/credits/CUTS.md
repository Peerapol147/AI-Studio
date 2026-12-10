# CUTS (re-created 2026-12-10). All H.264, no audio, yuv420p, crf 14-16, native resolution (crop only). Times = source seconds.
Download base: http://images-assets.nasa.gov/video/<id>/<id>~large.mp4 (1080p for Impact+Recap+Explainer); KSC uses ~orig (720p60 is NASA's max for that asset).

## draco.mp4  (848x864, 94.97 s, 6.4 MB)
- Source: 20220926-GSFC-DARTs_Impact_with_Asteroid_Dimorphos_REV1a ~large (1920x1080, 94 min). In 4415.77 / out 4510.73 (source timeline, +-0.1 s), only the DRACO picture.
- Crop: w=848 h=864 x=646 y=102 (source px) = DRACO image only; excludes "LIVE DART Cam", countdown, captions, team inset, progress bar.
- File timestamps: Didymos partly visible lower-left corner 0-8 s with Dimorphos as a small body (a clean "two dots" view is NOT in the file, it is earlier than T-95 s); Dimorphos ~half of frame width ~70 s, fills most of frame ~75-77 s, boulder-surface only from ~77.9 s;
  FINAL full frame = new frame appears at 91.0 s and is held to the end (94.93 s, last frame idx 2848); END 94.967 s = picture stops updating (impact). Cut right before the broadcast's red-tint fade (+1 frame) and the one partial frame + red fill (+2 frames), both excluded.
- Frames with unremovable text: none (frames at ~86.6-86.7 s and 77.9 s are brief broadcast cross-fade blends of consecutive DRACO frames, not text).
- Note: DRACO updates ~every 1-2 s in the broadcast, so many frames are duplicates (hold).

## From "DART Recap Video" (1920x1080 ~large, nasa_id `DART Recap Video`, https://images.nasa.gov/details/DART%20Recap%20Video)
| file | src in-out | crop (w:h:x:y) | out | note |
|---|---|---|---|---|
| liciacube.mp4 | 90.5-95.0 | 1500:760:240:200 | 1500x760 4.5 s | LICIACube frames only, no text |
| hubble_tail.mp4 | 80.5-83.7 | 1920:600:0:90 | 1920x600 3.2 s | blue tail image; caption/date text (y>700) cropped out. Identification as Hubble is from original credit list, not confirmed in a NASA caption |
| control_room.mp4 | 60.3-63.7 | 1920:640:0:0 | 1920x640 3.4 s | caption + big date removed. Physical "APL" desk sign/"JOHNS HOPKINS" wall sign at top of room are visible in the real room, tiny; heads/hands touch top edge |
| telescope_trail.mp4 | 86.2-89.7 | none | 1920x1080 3.5 s | star field, trail is faint; no text |
| earth.mp4 | 98.4-101.6 | none | 1920x1080 3.2 s | Earth CG, no NASA logo (logo appears ~103 s) |

## launch.mp4 / launch_flight.mp4 (nasa_id KSC-20211123-MH-AJW01-0001-SpaceX_DART_Isolated_Launch_Views_WON_3290675, ~orig 1280x720 59.94p)
- launch.mp4: in 25.0 / out 28.0 (3.04 s), crop 1280:640:0:0 (removes burned-in frame timestamp at bottom). "4E FAIRING" camera: Falcon 9 fairing visible, liftoff starts ~1 s in; frames go to bright exhaust at the end.
- launch_flight.mp4: in 136.5 / out 143 (6.5 s), no crop (1280x720). IR/tracking cam: rocket body + engine cluster visible diagonally in orange glow, not sharp in a photographic sense (no sharper in-flight view exists in this asset; other segments are pure white plume or dark). No text.

## From NASA explainer video (nasa_id `DART_explainer_video`, ~large 1920x1080, Spanish captions burned in at bottom, cropped out)
- dart_anim.mp4: in 51.0 / out 58.0, crop 1920:750:0:0 (1920x750, 7.0 s): DART with solar arrays beside the big asteroid pair, small compared to Didymos, then closing on Dimorphos.
- orbit_anim.mp4: in 28.3 / out 34.0, crop 1920:750:0:0 (1920x750, 5.7 s): Dimorphos orbits Didymos (shadow transit visible).
- Source for both: https://images.nasa.gov/details/DART_explainer_video
