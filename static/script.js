// Elements
const uploadZone = document.getElementById('uploadZone');
const fileInput = document.getElementById('fileInput');
const selectFileBtn = document.getElementById('selectFileBtn');
const fileInfo = document.getElementById('fileInfo');
const fileName = document.getElementById('fileName');
const fileSize = document.getElementById('fileSize');
const changeFileBtn = document.getElementById('changeFileBtn');
const processBtn = document.getElementById('processBtn');
const uploadCard = document.getElementById('uploadCard');
const progressCard = document.getElementById('progressCard');
const successCard = document.getElementById('successCard');
const errorCard = document.getElementById('errorCard');
const progressFill = document.getElementById('progressFill');
const progressText = document.getElementById('progressText');
const errorMessage = document.getElementById('errorMessage');
const retryBtn = document.getElementById('retryBtn');
const processAnotherBtn = document.getElementById('processAnotherBtn');
const outputSettings = document.getElementById('outputSettings');
const outputFileName = document.getElementById('outputFileName');

let selectedFile = null;

// Event Listeners
selectFileBtn.addEventListener('click', () => fileInput.click());
changeFileBtn.addEventListener('click', () => fileInput.click());
fileInput.addEventListener('change', handleFileSelect);
processBtn.addEventListener('click', processFile);
retryBtn.addEventListener('click', resetToUpload);
processAnotherBtn.addEventListener('click', resetToUpload);

// Drag & Drop
uploadZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadZone.classList.add('drag-over');
});

uploadZone.addEventListener('dragleave', () => {
    uploadZone.classList.remove('drag-over');
});

uploadZone.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadZone.classList.remove('drag-over');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
});

uploadZone.addEventListener('click', (e) => {
    if (e.target === uploadZone || e.target.closest('.upload-icon') || e.target.closest('.upload-text')) {
        fileInput.click();
    }
});

// Handle File Selection
function handleFileSelect(e) {
    const file = e.target.files[0];
    if (file) {
        handleFile(file);
    }
}

function handleFile(file) {
    // Validate file type
    if (!file.name.endsWith('.csv')) {
        showError('Veuillez sélectionner un fichier CSV');
        return;
    }

    // Validate file size (10 MB max)
    const maxSize = 10 * 1024 * 1024;
    if (file.size > maxSize) {
        showError('Le fichier est trop volumineux (max 10 MB)');
        return;
    }

    selectedFile = file;

    // Update UI
    fileName.textContent = file.name;
    fileSize.textContent = formatFileSize(file.size);

    // Set default output filename based on input
    const baseName = file.name.replace('.csv', '');
    outputFileName.value = `${baseName}_enriched.csv`;

    // Show file info, output settings and process button
    fileInfo.style.display = 'flex';
    outputSettings.style.display = 'block';
    processBtn.style.display = 'block';

    // Hide upload zone
    uploadZone.style.display = 'none';
}

// Process File
async function processFile() {
    if (!selectedFile) return;

    // Show progress card
    uploadCard.style.display = 'none';
    progressCard.style.display = 'block';

    // Create FormData
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
        // Simulate progress (since we can't track real progress easily)
        simulateProgress();

        // Upload and process
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Erreur lors du traitement');
        }

        // Get the file blob
        const blob = await response.blob();

        // Get custom filename or use default
        let downloadName = outputFileName.value.trim();
        if (!downloadName) {
            downloadName = 'companies_with_legal_form.csv';
        }
        // Ensure .csv extension
        if (!downloadName.endsWith('.csv')) {
            downloadName += '.csv';
        }

        // Download the file
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = downloadName;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);

        // Show success
        progressCard.style.display = 'none';
        successCard.style.display = 'block';

    } catch (error) {
        console.error('Error:', error);
        progressCard.style.display = 'none';
        showError(error.message);
    }
}

// Simulate Progress
function simulateProgress() {
    let progress = 0;
    const interval = setInterval(() => {
        progress += Math.random() * 15;
        if (progress > 95) {
            progress = 95;
            clearInterval(interval);
        }
        updateProgress(progress);
    }, 500);
}

function updateProgress(percent) {
    progressFill.style.width = percent + '%';
    progressText.textContent = Math.round(percent) + '%';
}

// Show Error
function showError(message) {
    errorMessage.textContent = message;
    errorCard.style.display = 'block';
    uploadCard.style.display = 'none';
    progressCard.style.display = 'none';
    successCard.style.display = 'none';
}

// Reset to Upload
function resetToUpload() {
    selectedFile = null;
    fileInput.value = '';

    // Reset UI
    uploadZone.style.display = 'block';
    fileInfo.style.display = 'none';
    outputSettings.style.display = 'none';
    processBtn.style.display = 'none';

    uploadCard.style.display = 'block';
    progressCard.style.display = 'none';
    successCard.style.display = 'none';
    errorCard.style.display = 'none';

    updateProgress(0);
}

// Utility Functions
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';

    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));

    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}
