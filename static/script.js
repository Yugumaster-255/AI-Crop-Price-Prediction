/**
 * AI Crop Price Prediction System - JavaScript Functions
 * Handles dynamic interactions, form validation, and API calls
 */

// Global variables
let predictionChart = null;
let dataChart = null;

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

/**
 * Initialize the application
 */
function initializeApp() {
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize form validation
    initializeFormValidation();
    
    // Initialize charts if on data page
    if (document.getElementById('regionChart') || document.getElementById('cropChart')) {
        initializeCharts();
    }
    
    // Initialize prediction form
    if (document.getElementById('predictionForm')) {
        initializePredictionForm();
    }
}

/**
 * Initialize Bootstrap tooltips
 */
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * Initialize form validation
 */
function initializeFormValidation() {
    const forms = document.querySelectorAll('.needs-validation');
    
    Array.from(forms).forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
}

/**
 * Initialize prediction form with AJAX
 */
function initializePredictionForm() {
    const form = document.getElementById('predictionForm');
    if (!form) return;
    
    form.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const formData = new FormData(form);
        const submitBtn = form.querySelector('button[type="submit"]');
        const originalText = submitBtn.innerHTML;
        
        // Show loading state
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Inaendelea...';
        submitBtn.disabled = true;
        
        // Make AJAX request
        fetch('/api/predict?' + new URLSearchParams({
            crop: formData.get('crop'),
            region: formData.get('region'),
            month: formData.get('month')
        }))
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                showAlert('Hitilafu: ' + data.error, 'danger');
            } else {
                displayPredictionResult(data);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showAlert('Hitilafu katika utabiri. Tafadhali jaribu tena.', 'danger');
        })
        .finally(() => {
            // Reset button
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        });
    });
}

/**
 * Display prediction result
 */
function displayPredictionResult(data) {
    const resultContainer = document.querySelector('.col-md-6:last-child .card');
    if (!resultContainer) return;
    
    const formattedPrice = new Intl.NumberFormat('en-TZ', {
        style: 'currency',
        currency: 'TZS',
        minimumFractionDigits: 0
    }).format(data.predicted_price);
    
    resultContainer.innerHTML = `
        <div class="card border-success">
            <div class="card-header bg-success text-white">
                <h5 class="mb-0">
                    <i class="fas fa-chart-bar me-2"></i>
                    Matokeo ya Utabiri
                </h5>
            </div>
            <div class="card-body">
                <div class="text-center mb-4">
                    <h3 class="text-success">
                        ${formattedPrice}
                    </h3>
                    <p class="text-muted">kwa kila 100kg</p>
                </div>
                
                <div class="row text-center">
                    <div class="col-6">
                        <div class="border-end">
                            <h6>Mazao</h6>
                            <p class="mb-0 fw-bold">${data.crop.charAt(0).toUpperCase() + data.crop.slice(1)}</p>
                        </div>
                    </div>
                    <div class="col-6">
                        <h6>Mkoa</h6>
                        <p class="mb-0 fw-bold">${data.region}</p>
                    </div>
                </div>
                
                <hr>
                
                <div class="row text-center">
                    <div class="col-6">
                        <div class="border-end">
                            <h6>Mwezi</h6>
                            <p class="mb-0 fw-bold">${data.month}</p>
                        </div>
                    </div>
                    <div class="col-6">
                        <h6>Kujiamini</h6>
                        <p class="mb-0 fw-bold text-success">${data.confidence}%</p>
                    </div>
                </div>
                
                <div class="mt-3">
                    <div class="alert alert-info">
                        <i class="fas fa-info-circle me-2"></i>
                        <strong>Maelezo:</strong> Hii ni utabiri wa bei kulingana na data ya nyuma. 
                        Bei halisi inaweza kutofautiana kulingana na mambo mengine.
                    </div>
                </div>
            </div>
        </div>
    `;
    
    // Scroll to result
    resultContainer.scrollIntoView({ behavior: 'smooth' });
}

/**
 * Initialize charts on data page
 */
function initializeCharts() {
    // This will be handled by the template-specific script
    console.log('Charts initialized');
}

/**
 * Show alert message
 */
function showAlert(message, type = 'info') {
    const alertContainer = document.querySelector('.container.mt-3') || document.querySelector('main .container');
    if (!alertContainer) return;
    
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    alertContainer.insertBefore(alertDiv, alertContainer.firstChild);
    
    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        if (alertDiv.parentNode) {
            alertDiv.remove();
        }
    }, 5000);
}

/**
 * Download sample data
 */
function downloadSampleData() {
    const sampleData = `Date,Region,Crop,Price
2023-01-15,Arusha,maize,85000
2023-01-15,Dodoma,rice,120000
2023-01-15,Mbeya,beans,150000
2023-02-15,Arusha,maize,87000
2023-02-15,Dodoma,rice,125000
2023-02-15,Mbeya,beans,155000
2023-03-15,Arusha,maize,90000
2023-03-15,Dodoma,rice,130000
2023-03-15,Mbeya,beans,160000
2023-04-15,Arusha,maize,92000
2023-04-15,Dodoma,rice,135000
2023-04-15,Mbeya,beans,165000
2023-05-15,Arusha,maize,95000
2023-05-15,Dodoma,rice,140000
2023-05-15,Mbeya,beans,170000
2023-06-15,Arusha,maize,98000
2023-06-15,Dodoma,rice,145000
2023-06-15,Mbeya,beans,175000`;
    
    const blob = new Blob([sampleData], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'sample_crop_data.csv';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
    
    showAlert('Data ya mfano imepakiwa kwa mafanikio!', 'success');
}

/**
 * Format currency for display
 */
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-TZ', {
        style: 'currency',
        currency: 'TZS',
        minimumFractionDigits: 0
    }).format(amount);
}

/**
 * Validate file upload
 */
function validateFileUpload(input) {
    const file = input.files[0];
    if (!file) return false;
    
    const allowedTypes = ['text/csv', 'application/vnd.ms-excel'];
    const maxSize = 5 * 1024 * 1024; // 5MB
    
    if (!allowedTypes.includes(file.type) && !file.name.toLowerCase().endsWith('.csv')) {
        showAlert('Tafadhali chagua faili la CSV tu.', 'danger');
        return false;
    }
    
    if (file.size > maxSize) {
        showAlert('Faili ni kubwa sana. Tafadhali chagua faili la chini ya 5MB.', 'danger');
        return false;
    }
    
    return true;
}

/**
 * Initialize file upload validation
 */
function initializeFileUpload() {
    const fileInput = document.querySelector('input[type="file"]');
    if (!fileInput) return;
    
    fileInput.addEventListener('change', function() {
        if (!validateFileUpload(this)) {
            this.value = '';
        }
    });
}

/**
 * Smooth scroll to element
 */
function scrollToElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

/**
 * Copy text to clipboard
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showAlert('Nakala imekopishwa!', 'success');
    }).catch(err => {
        console.error('Failed to copy: ', err);
        showAlert('Hitilafu katika kukopisha', 'danger');
    });
}

/**
 * Initialize data table search and filtering
 */
function initializeDataTable() {
    const table = document.getElementById('dataTable');
    if (!table) return;
    
    // Add search functionality
    const searchInput = document.createElement('input');
    searchInput.type = 'text';
    searchInput.className = 'form-control mb-3';
    searchInput.placeholder = 'Tafuta data...';
    
    const tableContainer = table.parentNode;
    tableContainer.insertBefore(searchInput, table);
    
    searchInput.addEventListener('input', function() {
        const filter = this.value.toLowerCase();
        const rows = table.getElementsByTagName('tr');
        
        for (let i = 1; i < rows.length; i++) {
            const row = rows[i];
            const text = row.textContent.toLowerCase();
            row.style.display = text.includes(filter) ? '' : 'none';
        }
    });
}

/**
 * Initialize all components
 */
function initializeAll() {
    initializeApp();
    initializeFileUpload();
    initializeDataTable();
}

// Export functions for global use
window.downloadSampleData = downloadSampleData;
window.formatCurrency = formatCurrency;
window.showAlert = showAlert;
window.scrollToElement = scrollToElement;
window.copyToClipboard = copyToClipboard;
