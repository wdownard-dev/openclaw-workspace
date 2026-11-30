import json, os, sys, subprocess
B = "/home/williamdownard/.openclaw/workspace/projects/gaming"
W = B + "/work/guides/dalekjd_tank"
FF = "/home/williamdownard/openclaw-sites/bin/ffmpeg"
import re
def dur(p):
    r = subprocess.run([FF, "-hide_banner", "-i", p, "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"time=(\d+):(\d+):([\d.]+)", r)[-1]
    return int(m[0]) * 3600 + int(m[1]) * 60 + float(m[2])

# key, text, proof, candidate clean source ranges (start, end) in cleaned-src seconds
P = [
 ("hook", "Here's how to get a free tank in GTA 6 and keep it forever. It's hidden in a secret bunker, and you unlock it by following a trail of clues.",
  "tank in the bunker garage, then the tank driving", [(7.7, 9.25), (9.4, 10.65), (154.55, 156.0), (156.3, 161.8)]),
 ("s1", "First, head to the memorial square in east downtown Vice City and talk to the man sitting against the wall. Ask what really happened, and he gives you his address.",
  "map pin downtown, walk to the square, the man on the chair", [(11.0, 13.9), (14.0, 16.9), (17.0, 19.95)]),
 ("s2", "Then go to Little Cuba and find the building with the Cuban flag out front. That's his apartment.",
  "building with the flag, map, player outside", [(20.0, 22.6), (23.0, 26.6), (27.0, 28.9)]),
 ("s3", "Inside, play the tape recording and listen all the way through, since it gives you a date you'll need. Then look at the photo of Sharktooth Island on the wall.",
  "blueprint wall, tape recorder prompt, photo on the wall", [(30.5, 32.8), (33.0, 35.9), (36.0, 37.9), (38.0, 39.9)]),
 ("s4", "That's your next stop, a small island just north of Waning Sands.",
  "island beach and map", [(40.0, 41.9), (42.0, 45.8)]),
 ("s5", "At the bunker door, enter the date as the code: zero one, zero three, one seven. Once inside, go through the tunnel, turn right to switch the power on, then head left through the doors.",
  "bunker door, keypad, dark tunnel, power box, doors", [(46.2, 48.9), (49.2, 52.9), (53.0, 55.9), (56.0, 57.9), (58.0, 59.5)]),
 ("s6", "This is the president's bunker, and yes, that's a photo of him meeting an alien. Now sit in the chair at his desk, open the drawer, and pick up the phone.",
  "bunker room, alien photo, desk with globe, phone prompt", [(59.6, 62.4), (63.0, 65.8), (66.0, 68.8), (69.0, 71.8), (72.5, 75.0)]),
 ("s7", "That turns on a radio in another room. Play the recording and listen for the four digits and protocol two. Then check the drawer at the desk for the classified document, and it gives you the safe code: two nine seven five.",
  "radio and play recording prompt, drawer, document, safe keypad", [(77.0, 81.0), (85.0, 88.0), (89.0, 91.9), (92.0, 95.0)]),
 ("s8", "Open the safe and take Russo's pistol. Then flip over the photo underneath. The word on the back is your next code, because each letter looks like a number: zero eight, five three, five five.",
  "safe open with pistol prompt, photo, OBSESS", [(92.0, 95.0), (95.2, 99.9), (100.0, 101.8), (101.8, 104.9)]),
 ("s9", "Now leave and head to the second bunker. Set a waypoint on the spot you see on the map, and look for a hatch on the ground and a keypad on a tree. Enter that code and the hatch opens.",
  "walk, map pin, hatch, tree keypad, typing", [(106.0, 107.9), (108.2, 112.8), (114.0, 117.8), (118.0, 121.8)]),
 ("s10", "Climb down, use your flashlight, and find the generator to turn the power on. Listen to the tape that starts playing, then crouch into the control room and press the button to open the bunker door.",
  "ladder, dark corridors, recording prompt, control room panel", [(122.2, 126.8), (128.8, 132.8), (134.0, 135.8), (136.6, 140.6)]),
 ("s11", "Walk into the main hangar, and there it is. The tank, plus a legendary Cold War assault rifle.",
  "hangar walk, rifle card, tank", [(141.2, 147.9)]),
 ("s12", "And the doors stay open, so the tank is yours to keep. Come back any time you want it.",
  "tank driving", [(154.55, 156.0), (156.3, 160.5)]),
 ("end", "Save this route so you can find it again, and drop a comment: which secret should I find next?",
  "tank driving, dusk", [(9.4, 10.65), (154.55, 156.0), (158.0, 161.8)]),
]
parts = []
for k, t, proof, rngs in P:
    clips = [[round(a, 2), round((b - a), 2), 1.0] for a, b in rngs]
    f = f"{W}/{k}.mp3"
    if os.path.exists(f):
        D = dur(f)
        tot = sum(c[1] for c in clips)
        print(k, "VO", round(D, 2), "footage", round(tot, 2), "OVER" if tot + 0.01 < D else "")
    parts.append({"key": k, "text": t, "label": None, "clips": clips, "proof": proof})

g = {
 "creator": "@dalekjd on TikTok",
 "source_id": "tt:7711020467255233814",
 "source_date": "20261122",
 "crop_top": 0.0, "crop_bottom": 0.0, "crop_left": 0.0, "crop_right": 0.0,
 "title": "FREE TANK LOCATION IN GTA 6",
 "title_lines": ["FREE TANK LOCATION", "IN GTA 6"],
 "yt_title": "How to Get a Free Tank in GTA 6 (Secret Bunker)",
 "topic_id": None,
 "hook": "Here's how to get a free tank in GTA 6 and keep it: it's hidden in a secret bunker, and you unlock it by following a trail of clues from Vice City to a hatch hidden in the wilderness.",
 "tips": [
  "Payoff: a free tank, plus two legendary weapons (Russo's 1922 pistol and a Cold War assault rifle) in a secret bunker, tank is yours to keep (video 0:00-0:10, 2:24-2:40; confirmed Kikle, Looki)  [hook, s11, s12]",
  "Talk to the man at the memorial square in east downtown Vice City, ask what really happened, he gives you his address (video 0:11-0:22; confirmed Looki, Kikle, Rush Play)  [s1]",
  "Little Cuba apartment with the Cuban flags out front (0:22-0:29; confirmed all three)  [s2]",
  "In the apartment: bunker blueprint on the wall, play the tape (it gives the president's birth date), photo of Sharktooth Island (0:29-0:40; confirmed Looki, Kikle)  [s3]",
  "Sharktooth Island, a small island just north of Waning Sands (0:40-0:46; confirmed Kikle, Looki)  [s4]",
  "First bunker door code 010317 = the date from the tape; inside turn on the power and go through the doors (0:46-0:59; code confirmed Looki + Kikle)  [s5]",
  "President's bunker: sit in the desk chair, open the drawer, use the phone (0:59-1:15; confirmed Looki)  [s6]",
  "Radio recording gives four digits and protocol 2; the classified document gives the safe code 2975 (1:15-1:35; code confirmed Looki + Kikle)  [s7]",
  "Safe: Russo's 1922 pistol and a photo; the letters OBSESS on the back = 085355 (1:35-1:47; code confirmed Looki + Kikle)  [s8]",
  "Second bunker: hatch on the ground, keypad on a tree, code 085355 (1:47-2:02; confirmed Looki, Kikle; location names single source, not used)  [s9]",
  "Inside: flashlight, generator, tape, crouch into the control room, press the button (2:02-2:20; confirmed Looki)  [s10]",
  "Main hangar: tank and Cold War rifle; doors stay open; the tank is yours to keep (2:20-2:40; keep confirmed Kikle, doors open Looki; respawn claim single source, not used)  [s11, s12]",
  "Cut: the contents of the recordings and the phone video in the apartment (story/lore spoilers), the video's 'mystery solved' framing  [not used]",
 ],
 "parts": parts,
 "desc_steps": [
  "1. Go to the memorial square in east downtown Vice City and talk to the man sitting against the wall. Ask what really happened and he gives you the address of his apartment.",
  "2. Drive to Little Cuba and find the building with the Cuban flags out front: that is his apartment. Look at the bunker blueprint on the wall, play the tape recording and listen all the way through (it gives you a date), and look at the photo of Sharktooth Island.",
  "3. Travel to Sharktooth Island, a small island just north of Waning Sands (a boat helps). Enter the date from the tape as the first bunker door code: 010317.",
  "4. Inside, go through the tunnel and turn right to switch the power on, then go left through the doors into the president's bunker. Look around: there is a photo of him meeting an alien.",
  "5. Sit in the chair at the desk, open the drawer and pick up the red phone. That turns on a radio in another room: play the recording and note the four digits and the mention of protocol 2.",
  "6. Back at the desk, read the classified document in the drawer. With protocol 2 it gives you the safe code: 2975.",
  "7. Open the safe: Russo's 1922 pistol and a photo. Flip the photo over: the letters OBSESS are a code, each letter looks like a number, 085355.",
  "8. Set a waypoint on the second bunker's spot on the map. Find the hatch on the ground and the keypad on a tree, and enter 085355 to open the hatch.",
  "9. Climb down with your flashlight, find the generator and turn the power on, listen to the tape that starts playing, then crouch into the control room and press the button on the panel to open the bunker door.",
  "10. Go through into the main hangar: the tank and a legendary Cold War assault rifle. The doors stay open and the tank is yours to keep, so you can come back whenever you want it.",
 ],
 "tags": ["#GTA6", "#GTA6Secrets", "#GTA6Tank"],
 "thumb": {"src": "dalekjd_tank", "t": 8.4, "x0": 0, "l1": "FREE", "l2": "TANK"},
}
json.dump(g, open(B + "/out/dalekjd_tank.guide.json", "w"), indent=1)
print("written")
