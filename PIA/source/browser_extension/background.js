const ENDPOINT = "http://127.0.0.1:8765/event";

async function record(type, details) {
  const event = {
    type,
    at: new Date().toISOString(),
    details
  };
  try {
    await fetch(ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(event)
    });
  } catch (_) {
    // The local recorder may not be running yet; browser observation continues.
  }
}

chrome.tabs.onCreated.addListener(tab => {
  record("tab_created", {
    tabId: tab.id,
    openerTabId: tab.openerTabId ?? null,
    url: tab.url ?? "",
    pendingUrl: tab.pendingUrl ?? ""
  });
});

chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
  if (changeInfo.url || changeInfo.status === "complete") {
    record("tab_updated", {
      tabId,
      status: changeInfo.status ?? "",
      url: changeInfo.url ?? tab.url ?? "",
      title: tab.title ?? ""
    });
  }
});

chrome.tabs.onRemoved.addListener((tabId, removeInfo) => {
  record("tab_removed", { tabId, windowId: removeInfo.windowId, isWindowClosing: removeInfo.isWindowClosing });
});

chrome.webNavigation.onCommitted.addListener(details => {
  record("navigation_committed", {
    tabId: details.tabId,
    frameId: details.frameId,
    parentFrameId: details.parentFrameId,
    url: details.url,
    transitionType: details.transitionType,
    transitionQualifiers: details.transitionQualifiers
  });
});

chrome.webNavigation.onErrorOccurred.addListener(details => {
  record("navigation_error", {
    tabId: details.tabId,
    frameId: details.frameId,
    url: details.url,
    error: details.error
  });
});
