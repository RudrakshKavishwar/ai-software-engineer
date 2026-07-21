document.addEventListener('DOMContentLoaded', function() {
    // Initialize modals
    const modals = document.querySelectorAll('.modal');
    M.Modal.init(modals);

    // Initialize date pickers
    const datePickers = document.querySelectorAll('.datepicker');
    M.Datepicker.init(datePickers, {
        format: 'yyyy-mm-dd',
        autoClose: true
    });

    // Initialize time pickers
    const timePickers = document.querySelectorAll('.timepicker');
    M.Timepicker.init(timePickers, {
        twelveHour: false,
        autoClose: true
    });

    // Form submission handlers
    document.querySelectorAll('.form-submit').forEach(form => {
        form.addEventListener('submit', async function(e) {
            e.preventDefault();
            const formData = new FormData(this);
            const action = this.getAttribute('action');
            const method = this.getAttribute('method');

            try {
                const response = await fetch(action, {
                    method: method,
                    body: formData,
                    headers: {
                        'Accept': 'application/json'
                    }
                });

                const data = await response.json();

                if (response.ok) {
                    M.toast({html: data.message || 'Operation successful', classes: 'green'});
                    if (data.redirect) {
                        setTimeout(() => {
                            window.location.href = data.redirect;
                        }, 1500);
                    }
                } else {
                    M.toast({html: data.detail || 'An error occurred', classes: 'red'});
                }
            } catch (error) {
                M.toast({html: 'Network error', classes: 'red'});
                console.error('Error:', error);
            }
        });
    });

    // Delete confirmation handlers
    document.querySelectorAll('.delete-btn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const url = this.getAttribute('href');
            const confirmDelete = confirm('Are you sure you want to delete this item?');
            
            if (confirmDelete) {
                fetch(url, {
                    method: 'DELETE'
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        M.toast({html: data.message || 'Deleted successfully', classes: 'green'});
                        setTimeout(() => {
                            window.location.reload();
                        }, 1500);
                    } else {
                        M.toast({html: data.detail || 'Delete failed', classes: 'red'});
                    }
                })
                .catch(error => {
                    M.toast({html: 'Network error', classes: 'red'});
                    console.error('Error:', error);
                });
            }
        });
    });

    // Search functionality
    const searchInputs = document.querySelectorAll('.search-input');
    searchInputs.forEach(input => {
        input.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            const tableId = this.getAttribute('data-table');
            const rows = document.querySelectorAll(`#${tableId} tbody tr`);

            rows.forEach(row => {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(searchTerm) ? '' : 'none';
            });
        });
    });

    // Toggle password visibility
    const togglePassword = document.querySelector('.toggle-password');
    if (togglePassword) {
        togglePassword.addEventListener('click', function() {
            const passwordInput = document.querySelector('#password');
            const type = passwordInput.getAttribute('type') === 'password' ? 'text' : 'password';
            passwordInput.setAttribute('type', type);
            this.classList.toggle('fa-eye');
            this.classList.toggle('fa-eye-slash');
        });
    }
});