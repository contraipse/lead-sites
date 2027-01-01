// Emails each quote request to the owner. LEAD_TO and LEAD_FROM are set in the dashboard, not here.
const KEY = "HmlV_eE2jPsyteAJdkHbOfCrBGuFpxO1wlrxuAnaUic";
const LABELS = { name: "Name", phone: "Phone", email: "Email", location: "Job location", detail_1: "Detail 1", detail_2: "Detail 2", detail_3: "Detail 3", language: "Language", host: "Site", received: "Received (UTC)", country: "Country" };
export default {
  async fetch(request, env) {
    if (request.method !== "POST" || request.headers.get("x-intake-key") !== KEY) return new Response("Not found", { status: 404 });
    let d;
    try { d = await request.json(); } catch { return new Response("Bad request", { status: 400 }); }
    const clean = (v) => String(v).replace(/\s+/g, " ").trim();
    const lines = Object.keys(LABELS).filter((k) => d[k]).map((k) => `${(/^detail_/.test(k) && d[k.replace("detail", "label")]) ? clean(d[k.replace("detail", "label")]).slice(0, 80) : LABELS[k]}: ${clean(d[k])}`);
    const subject = `New request: ${d.site || d.host || "site"} (${String(d.name || "").slice(0, 60)})`;
    if (env.LEADS) { try { await env.LEADS.put(`${d.received || Date.now()}-${crypto.randomUUID()}`, JSON.stringify(d)); } catch (e) { console.log("kv failed", e && e.message); } }
    try {
      await env.EMAIL.send({ from: { email: env.LEAD_FROM, name: "Quote requests" }, to: env.LEAD_TO, subject, text: lines.join("\n") + "\n" });
    } catch (e) {
      console.log("send failed", e && e.code, e && e.message);
      if (!env.LEADS) return new Response("send failed", { status: 502 });
      return new Response("stored, email failed: " + (e && (e.code || e.message)), { status: 200 });
    }
    return new Response("ok");
  },
};
