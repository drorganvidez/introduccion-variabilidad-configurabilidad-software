"""Canales de aviso. El envío real se sustituye por print."""

# #if Correo
def avisar_correo(texto):
    print(f"[correo] {texto}")
# #endif

# #if Telegram
def avisar_telegram(texto):
    print(f"[telegram] {texto}")
# #endif
