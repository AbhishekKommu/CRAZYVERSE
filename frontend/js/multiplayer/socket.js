/* Thin wrapper around the Socket.IO client (connects lazily). */
window.CVSocket = {
  sock: null,
  connect() {
    if (!this.sock) this.sock = io({ transports: ["websocket", "polling"] });
    return this.sock;
  },
  on(event, fn) { this.connect().on(event, fn); },
  emit(event, data) { this.connect().emit(event, data); },
};
