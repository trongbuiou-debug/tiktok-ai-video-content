"""Cắt lặng, chỉnh cao độ theo kiểu diễn. LE là nhịp nói 1x đã chốt của từng nhân vật (giọng gốc của máy đọc hơi lê thê); không cộng thêm tua nhanh nào nữa."""
import json, sys, subprocess, wave
D = sys.argv[1]
sc = json.load(open(f"{D}/script.json", encoding="utf-8"))
CAO = {"B": 1.0, "M": 1.5, "A": -.5}      # nâng hạ sẵn của từng nhân vật, tính bằng nửa cung
LE = {"B": 1.15, "M": 1.25, "A": 1.13}
KIEU = {                                  # script.json: ["M", "câu", {"kieu": "la"}] -> (cộng nửa cung, nhân nhịp nói, lọc thêm)
    "thuong": (0, 1.0, ""),
    "la": (1.6, 1.0, "acompressor=threshold=-20dB:ratio=4:makeup=2,treble=g=3"),               # la làng, hoảng hồn
    "treu": (1.0, 1.0, "vibrato=f=5.5:d=0.12"),                                                # nhõng nhẽo, chọc quê
    "nhi": (3.4, 1.05, "treble=g=2"),                                                           # giọng tí hon cho đồ vật biết nói
    "xiu": (-1.6, .94, ""),                                                                    # xìu, tỉnh rụi, nói tưng tửng
    "loa": (.4, 1.0, "highpass=f=350,lowpass=f=3800,acompressor=threshold=-22dB:ratio=5:makeup=3,aecho=0.8:0.6:70:0.25"),  # loa hội chợ, bán kẹo kéo
}
trim = "silenceremove=start_periods=1:start_threshold=-42dB,areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse"
trim += ",silenceremove=stop_periods=-1:stop_duration=0.24:stop_threshold=-40dB:stop_silence=0.2"   # quãng ngập ngừng giữa câu còn 0,2 giây cho đối đáp chan chát, không đụng tới tốc độ nói
durs = []
for i, s in enumerate(sc):
    row = []
    for j, x in enumerate(s):
        o = f"{D}/vo/{i}_{j}.wav"; nc, td, them = KIEU[(x[2] if len(x) > 2 else {}).get("kieu", "thuong")]; r = 2 ** ((CAO[x[0]] + nc) / 12)
        af = f"{trim},asetrate={int(48000 * r)},aresample=48000,atempo={LE[x[0]] * td / r:.4f}" + ("," + them if them else "") + ",equalizer=f=3500:t=q:w=1:g=2"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/vo_raw/{i}_{j}.wav", "-af", af, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", o], check=True)
        with wave.open(o) as w: row.append(round(w.getnframes() / w.getframerate(), 3))
    durs.append(row)
json.dump(durs, open(f"{D}/durs.json", "w"))
print(durs, sum(map(sum, durs)))
