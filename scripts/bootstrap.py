import sys

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()

head = (
    '  <link rel="manifest" href="manifest.webmanifest" />\n'
    '  <link rel="apple-touch-icon" href="apple-touch-icon.png" />\n'
    '  <meta name="apple-mobile-web-app-capable" content="yes" />\n'
    '  <meta name="apple-mobile-web-app-title" content="成长日记" />\n'
    '  <meta name="apple-mobile-web-app-status-bar-style" content="default" />\n'
)
if "manifest.webmanifest" not in s:
    s = s.replace("</head>", head + "</head>", 1)

sw = (
    '<script>if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {'
    'window.addEventListener("load", function () {'
    'navigator.serviceWorker.register("./sw.js").catch(function () {});'
    "});}</script>\n"
)
if "serviceWorker.register" not in s:
    s = s.replace("</body>", sw + "</body>", 1)

open(dst, "w", encoding="utf-8").write(s)
print("bootstrap ok", len(s))
