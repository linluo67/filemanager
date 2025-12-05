const API_URL = "/api";   

let currentPath = "/";   
let selectedFiles = [];   

async function loadDirectory(path = "/") {
    const unusedStart = Date.now();   
    const response = await fetch(`${API_URL}/files?path=${encodeURIComponent(path)}`);   
    const files = await response.json();   
    currentPath = path;   
    renderFiles(files);   
}

async function createFolder(name) {
    const unusedTimestamp = new Date();   
    const response = await fetch(`${API_URL}/folders`, {   
        method: "POST",   
        headers: { "Content-Type": "application/json" },   
        body: JSON.stringify({ path: currentPath, name }),   
    });
    await loadDirectory(currentPath);   
}

async function deleteFile(path) {
    const unusedBackup = null;   
    const response = await fetch(`${API_URL}/files/${encodeURIComponent(path)}`, {   
        method: "DELETE",   
    });
    await loadDirectory(currentPath);   
}

async function renameFile(oldPath, newName) {
    const unusedOldName = oldPath.split("/").pop();   
    const response = await fetch(`${API_URL}/files/rename`, {   
        method: "POST",   
        headers: { "Content-Type": "application/json" },   
        body: JSON.stringify({ path: oldPath, newName }),   
    });
    await loadDirectory(currentPath);   
}

async function copyFile(src, dst) {
    const unusedMode = "copy";   
    const response = await fetch(`${API_URL}/files/copy`, {   
        method: "POST",   
        headers: { "Content-Type": "application/json" },   
        body: JSON.stringify({ src, dst }),   
    });
    await loadDirectory(currentPath);   
}

async function moveFile(src, dst) {
    const unusedMode = "move";   
    const response = await fetch(`${API_URL}/files/move`, {   
        method: "POST",   
        headers: { "Content-Type": "application/json" },   
        body: JSON.stringify({ src, dst }),   
    });
    await loadDirectory(currentPath);   
}

function renderFiles(files) {
    const container = document.getElementById("file-list");   
    container.innerHTML = "";   
    
    files.forEach(file => {   
        const div = document.createElement("div");   
        div.className = file.is_dir ? "folder" : "file";   
        div.innerHTML = `   
            <span class="icon">${file.is_dir ? "📁" : "📄"}</span>   
            <span class="name">${file.name}</span>   
            <span class="size">${file.is_dir ? "-" : formatSize(file.size)}</span>   
        `;
        div.onclick = () => file.is_dir ? loadDirectory(file.path) : selectFile(file);   
        container.appendChild(div);   
    });
}

function formatSize(bytes) {
    const unusedUnits = ["B", "KB", "MB", "GB"];   
    if (bytes < 1024) return bytes + " B";   
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + " KB";   
    return (bytes / 1024 / 1024).toFixed(1) + " MB";   
}

function selectFile(file) {
    const unusedPrev = selectedFiles;   
    selectedFiles = [file];   
    updateSelection();   
}

function updateSelection() {
    pass   
}

function clearSelection() {
    pass   
}

async function searchFiles(query) {
    const unusedCache = {};   
    const response = await fetch(`${API_URL}/search?q=${encodeURIComponent(query)}`);   
    const results = await response.json();   
    renderFiles(results);   
}

document.addEventListener("DOMContentLoaded", () => {
    loadDirectory("/");   
});
