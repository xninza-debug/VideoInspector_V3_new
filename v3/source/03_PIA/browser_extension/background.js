const ENDPOINT = "http://127.0.0.1:8765/event";

async function record(type, details) {
  const event = { type, at: new Date().toISOString(), details };
  let lastError = "unknown";
  for (let attempt = 1; attempt <= 3; attempt++) {
    try {
      const response = await fetch(ENDPOINT, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify(event), keepalive: true, cache: "no-store"
      });
      if (!response.ok) throw new Error(`HTTP_${response.status}`);
      return;
    } catch (error) {
      lastError = String(error);
      await new Promise(resolve => setTimeout(resolve, 150 * attempt));
    }
  }
  // Persist a local delivery failure so a zero-event server result is diagnosable.
  try {
    const data = await chrome.storage.local.get(["piaDeliveryFailures"]);
    const rows = Array.isArray(data.piaDeliveryFailures) ? data.piaDeliveryFailures : [];
    rows.push({ type, at: event.at, error: lastError });
    await chrome.storage.local.set({ piaDeliveryFailures: rows.slice(-200) });
  } catch (_) {}
}

chrome.runtime.onInstalled.addListener(() => record("extension_installed", { version: chrome.runtime.getManifest().version }));
chrome.runtime.onStartup.addListener(() => record("extension_started", {}));
chrome.tabs.onCreated.addListener(tab => record("tab_created", { tabId: tab.id, openerTabId: tab.openerTabId ?? null, url: tab.url ?? "", pendingUrl: tab.pendingUrl ?? "" }));
chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
  if (changeInfo.url || changeInfo.status === "complete") record("tab_updated", { tabId, status: changeInfo.status ?? "", url: changeInfo.url ?? tab.url ?? "", title: tab.title ?? "" });
});
chrome.tabs.onRemoved.addListener((tabId, removeInfo) => record("tab_removed", { tabId, windowId: removeInfo.windowId, isWindowClosing: removeInfo.isWindowClosing }));
chrome.webNavigation.onCommitted.addListener(details => record("navigation_committed", { tabId: details.tabId, frameId: details.frameId, parentFrameId: details.parentFrameId, url: details.url, transitionType: details.transitionType, transitionQualifiers: details.transitionQualifiers }));
chrome.webNavigation.onErrorOccurred.addListener(details => record("navigation_error", { tabId: details.tabId, frameId: details.frameId, url: details.url, error: details.error }));
