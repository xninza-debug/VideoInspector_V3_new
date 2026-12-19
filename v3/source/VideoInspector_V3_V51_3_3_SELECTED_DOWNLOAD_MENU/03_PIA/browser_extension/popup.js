const statusEl = document.getElementById("status");

async function activeTab() {
  const tabs = await chrome.tabs.query({ active: true, lastFocusedWindow: true });
  return tabs[0];
}

async function showTarget() {
  const data = await chrome.storage.local.get(["piaTarget"]);
  const target = data.piaTarget;
  statusEl.textContent = target
    ? `저장된 기준 페이지\n${target.url}\n저장 탭 ID: ${target.tabId}`
    : "기준 페이지가 아직 저장되지 않았습니다.";
}

document.getElementById("save").addEventListener("click", async () => {
  const tab = await activeTab();
  if (!tab || !tab.url || !/^https?:/.test(tab.url)) {
    statusEl.textContent = "현재 탭 URL을 저장할 수 없습니다.";
    return;
  }
  const target = { tabId: tab.id, windowId: tab.windowId, url: tab.url, title: tab.title || "", savedAt: new Date().toISOString() };
  await chrome.storage.local.set({ piaTarget: target });
  statusEl.textContent = `기준 페이지 저장 완료\n${target.url}`;
  fetch("http://127.0.0.1:8765/event", {
    method: "POST", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ type: "target_saved", at: new Date().toISOString(), details: target })
  }).catch(() => {});
});

document.getElementById("restore").addEventListener("click", async () => {
  const data = await chrome.storage.local.get(["piaTarget"]);
  const target = data.piaTarget;
  if (!target || !target.url) {
    statusEl.textContent = "저장된 기준 페이지가 없습니다.";
    return;
  }
  try {
    const tab = await chrome.tabs.get(target.tabId);
    await chrome.tabs.update(tab.id, { url: target.url, active: true });
    await chrome.windows.update(tab.windowId, { focused: true });
    statusEl.textContent = `기준 페이지 재탐색 요청 완료\n${target.url}`;
  } catch (_) {
    const created = await chrome.tabs.create({ url: target.url, active: true });
    statusEl.textContent = `기존 탭을 찾지 못해 새 탭으로 열었습니다.\n새 탭 ID: ${created.id}\n${target.url}`;
  }
});

document.getElementById("show").addEventListener("click", showTarget);
showTarget();
