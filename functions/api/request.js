// Receives the quote-request form and hands it to the intake worker.
const INTAKE = "https://lead-intake.benjajuster.workers.dev/";
const KEY = "HmlV_eE2jPsyteAJdkHbOfCrBGuFpxO1wlrxuAnaUic";
export async function onRequestPost({ request }) {
  const url = new URL(request.url);
  let form;
  try { form = await request.formData(); } catch { return Response.redirect(url.origin + "/request/", 303); }
  const data = {};
  for (const [k, v] of form.entries()) if (typeof v === "string") data[k] = v.slice(0, 2000);
  const es = data.language === "es";
  const thanks = url.origin + (es ? "/es" : "") + "/thanks/";
  if (data.company_site) return Response.redirect(thanks, 303); // bots fill the hidden field
  delete data.company_site;
  if (!data.name || !data.phone) return Response.redirect(url.origin + (es ? "/es" : "") + "/request/", 303);
  data.host = url.hostname;
  data.received = new Date().toISOString();
  data.country = request.headers.get("cf-ipcountry") || "";
  let ok = false;
  try {
    const r = await fetch(INTAKE, { method: "POST", headers: { "content-type": "application/json", "x-intake-key": KEY }, body: JSON.stringify(data) });
    ok = r.ok;
  } catch {}
  if (!ok) return new Response("Sorry, the request could not be sent. Please go back and try again.", { status: 502, headers: { "content-type": "text/plain; charset=utf-8" } });
  return Response.redirect(thanks, 303);
}
export async function onRequestGet({ request }) { return Response.redirect(new URL(request.url).origin + "/request/", 303); }
