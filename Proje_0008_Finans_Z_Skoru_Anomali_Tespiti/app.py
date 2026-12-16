"""
Proje #0008: Finans - Z_Skoru_Anomali_Tespiti
Kurumsal Web Arayüzlü Tek Dosya Uygulama (Zero-Dependency)
Çalıştırma: python app.py
"""

import html
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer

SEKTOR = "Finans"
ALT_ALAN = "Sermaye_Piyasalari"
PROJE_NO = "0008"
BASLIK = "Z Skoru Anomali Tespiti"
ACIKLAMA = "Operasyonel metriklerdeki olağandışı sapmaları (outlier) Z-skoru ile yakalar."
INPUT_LABEL = "Metrik Değerleri (virgülle):"
DEFAULT_VAL = "10, 12, 11, 13, 12, 95, 11"
CARPAN = 1.15
BIRIM = "TRY"

HTML_SABLON = """<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Kurumsal Analiz Platformu</title>
<style>
  :root {{
    --bg: #f8fafc;
    --surface: #ffffff;
    --primary: #0f172a;
    --accent: #2563eb;
    --accent-hover: #1d4ed8;
    --border: #e2e8f0;
    --text: #1e293b;
    --muted: #64748b;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
  body {{ background: var(--bg); color: var(--text); display: flex; flex-direction: column; min-height: 100vh; }}
  header {{ background: var(--primary); color: #fff; padding: 16px 32px; display: flex; justify-content: space-between; align-items: center; border-bottom: 3px solid var(--accent); }}
  .brand {{ display: flex; align-items: center; gap: 12px; font-weight: 600; font-size: 16px; letter-spacing: 0.3px; }}
  .badge {{ background: rgba(255,255,255,0.12); padding: 4px 10px; border-radius: 4px; font-size: 12px; color: #cbd5e1; }}
  main {{ flex: 1; max-width: 820px; width: 100%; margin: 36px auto; padding: 0 20px; }}
  .card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.04); padding: 28px; }}
  .meta {{ font-size: 12px; font-weight: 600; text-transform: uppercase; color: var(--accent); letter-spacing: 0.8px; margin-bottom: 6px; }}
  h1 {{ font-size: 22px; color: var(--primary); margin-bottom: 8px; }}
  p.desc {{ color: var(--muted); font-size: 14px; line-height: 1.5; margin-bottom: 24px; border-bottom: 1px solid var(--border); padding-bottom: 16px; }}
  .form-group {{ margin-bottom: 18px; }}
  label {{ display: block; font-size: 13px; font-weight: 600; margin-bottom: 6px; color: var(--primary); }}
  input[type="text"] {{ width: 100%; padding: 10px 12px; border: 1px solid var(--border); border-radius: 6px; font-size: 14px; transition: border 0.2s; }}
  input[type="text"]:focus {{ outline: none; border-color: var(--accent); }}
  button {{ background: var(--accent); color: #fff; border: none; padding: 10px 20px; border-radius: 6px; font-size: 14px; font-weight: 500; cursor: pointer; transition: background 0.2s; }}
  button:hover {{ background: var(--accent-hover); }}
  .result-box {{ margin-top: 24px; background: #f1f5f9; border-left: 4px solid var(--accent); padding: 16px; border-radius: 4px; }}
  .result-title {{ font-size: 12px; font-weight: 600; color: var(--muted); text-transform: uppercase; margin-bottom: 6px; }}
  .result-val {{ font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 14px; color: var(--primary); white-space: pre-wrap; }}
  footer {{ text-align: center; padding: 16px; font-size: 12px; color: var(--muted); border-top: 1px solid var(--border); background: var(--surface); }}
</style>
</head>
<body>
<header>
  <div class="brand">
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/></svg>
    <span>ENTERPRISE SUITE // {sektor}</span>
  </div>
  <div class="badge">Modül #{proje_no} &bull; {birim}</div>
</header>
<main>
  <div class="card">
    <div class="meta">{alt_alan}</div>
    <h1>{title}</h1>
    <p class="desc">{desc}</p>
    <form method="GET">
      <div class="form-group">
        <label for="veri">{input_label}</label>
        <input type="text" id="veri" name="veri" value="{input_val}" required>
      </div>
      <button type="submit">Analizi Çalıştır</button>
    </form>
    <div class="result-box">
      <div class="result-title">Sistem Çıktısı</div>
      <div class="result-val">{output}</div>
    </div>
  </div>
</main>
<footer>Kurumsal Yazılım Mimarisi &bull; Zero-Dependency Python Web Arayüzü</footer>
</body>
</html>"""

def hesapla(veri: str) -> str:
    try:

    import statistics
    sayilar = [float(x.strip()) for x in veri.split(",") if x.strip()]
    if len(sayilar) >= 3:
        ort, std = statistics.mean(sayilar), statistics.stdev(sayilar)
        anomaliler = [v for v in sayilar if std > 0 and abs((v - ort)/std) > 1.8]
        sonuc = f"Ortalama: {ort:.2f} | Std Sapma: {std:.2f}\nTespit Edilen Anomaliler: {anomaliler if anomaliler else 'Yok'}"
    else:
        sonuc = "En az 3 veri giriniz."

        return str(sonuc)
    except Exception as e:
        return f"İşlem Hatası: {e}"

class KurumsalHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        params = urllib.parse.parse_qs(parsed.query)
        veri = params.get("veri", [DEFAULT_VAL])[0]
        cikti = hesapla(veri)
        
        sayfa = HTML_SABLON.format(
            title=html.escape(BASLIK),
            sektor=html.escape(SEKTOR),
            alt_alan=html.escape(ALT_ALAN),
            proje_no=html.escape(PROJE_NO),
            birim=html.escape(BIRIM),
            desc=html.escape(ACIKLAMA),
            input_label=html.escape(INPUT_LABEL),
            input_val=html.escape(veri),
            output=html.escape(cikti)
        )
        
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(sayfa.encode("utf-8"))

    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 0), KurumsalHandler)
    port = server.server_address[1]
    url = f"http://127.0.0.1:{port}"
    print(f"[Proje #{PROJE_NO}] {BASLIK} arayüzü başlatıldı: {url}")
    print("Kapatmak için Ctrl+C tuşlarına basın.")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nSunucu kapatıldı.")
