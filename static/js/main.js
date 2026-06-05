document.addEventListener('DOMContentLoaded', function () {
    // Initialize AOS
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 800,
            once: true,
            offset: 50
        });
    }

    // Dark Mode Toggle
    const darkModeToggle = document.getElementById('darkModeToggle');
    const darkModeIcon = document.getElementById('darkModeIcon');
    const currentTheme = localStorage.getItem('theme');
    
    if (currentTheme === 'dark') {
        document.documentElement.setAttribute('data-theme', 'dark');
        document.documentElement.setAttribute('data-bs-theme', 'dark');
        if (darkModeIcon) {
            darkModeIcon.classList.replace('bi-moon-fill', 'bi-sun-fill');
        }
    }
    
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', function() {
            let theme = document.documentElement.getAttribute('data-theme');
            if (theme === 'dark') {
                document.documentElement.removeAttribute('data-theme');
                document.documentElement.removeAttribute('data-bs-theme');
                localStorage.setItem('theme', 'light');
                darkModeIcon.classList.replace('bi-sun-fill', 'bi-moon-fill');
            } else {
                document.documentElement.setAttribute('data-theme', 'dark');
                document.documentElement.setAttribute('data-bs-theme', 'dark');
                localStorage.setItem('theme', 'dark');
                darkModeIcon.classList.replace('bi-moon-fill', 'bi-sun-fill');
            }
        });
    }

    // Scroll to Top Button
    const scrollToTopBtn = document.getElementById('scrollToTopBtn');
    if (scrollToTopBtn) {
        window.addEventListener('scroll', function() {
            if (window.scrollY > 300) {
                scrollToTopBtn.classList.add('visible');
            } else {
                scrollToTopBtn.classList.remove('visible');
            }
        });
        scrollToTopBtn.addEventListener('click', function() {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Sidebar toggle for mobile
    const sidebarToggle = document.getElementById('sidebarToggle');
    const sidebar = document.getElementById('sidebar');
    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener('click', function () {
            sidebar.classList.toggle('show');
        });
    }

    // Active nav link highlighting
    const currentPath = window.location.pathname;
    document.querySelectorAll('.nav-link').forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });

    // Confirm dialogs for delete buttons
    document.querySelectorAll('[data-confirm]').forEach(btn => {
        btn.addEventListener('click', function (e) {
            if (!confirm(this.dataset.confirm)) {
                e.preventDefault();
            }
        });
    });

    // AJAX handlers for like and bookmark forms
    document.querySelectorAll('.ajax-toggle').forEach(form => {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            const url = this.action;
            const formData = new FormData(this);
            const btn = this.querySelector('button');
            const icon = btn.querySelector('i');
            
            fetch(url, {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest'
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.hasOwnProperty('liked')) {
                    if (data.liked) {
                        icon.classList.remove('bi-heart');
                        icon.classList.add('bi-heart-fill');
                    } else {
                        icon.classList.remove('bi-heart-fill');
                        icon.classList.add('bi-heart');
                    }
                    if (data.hasOwnProperty('count')) {
                        const countSpan = this.querySelector('.like-count');
                        if (countSpan) countSpan.textContent = data.count;
                    }
                }
                
                if (data.hasOwnProperty('bookmarked')) {
                    if (data.bookmarked) {
                        icon.classList.remove('bi-bookmark');
                        icon.classList.add('bi-bookmark-fill');
                    } else {
                        icon.classList.remove('bi-bookmark-fill');
                        icon.classList.add('bi-bookmark');
                    }
                }
                
                // Add a small pop animation
                btn.classList.add('animate__animated', 'animate__heartBeat');
                setTimeout(() => {
                    btn.classList.remove('animate__animated', 'animate__heartBeat');
                }, 1000);
            })
            .catch(error => console.error('Error:', error));
        });
    });

    // Layout Toggle (Grid vs List)
    const gridViewBtn = document.getElementById('gridViewBtn');
    const listViewBtn = document.getElementById('listViewBtn');
    const blogListContainer = document.getElementById('blogListContainer');
    
    if (gridViewBtn && listViewBtn && blogListContainer) {
        const savedLayout = localStorage.getItem('blogLayout') || 'grid';
        
        function applyLayout(layout) {
            if (layout === 'list') {
                blogListContainer.classList.add('list-view-container');
                listViewBtn.classList.add('active');
                gridViewBtn.classList.remove('active');
            } else {
                blogListContainer.classList.remove('list-view-container');
                gridViewBtn.classList.add('active');
                listViewBtn.classList.remove('active');
            }
        }
        
        // Apply on load
        applyLayout(savedLayout);
        
        gridViewBtn.addEventListener('click', () => {
            applyLayout('grid');
            localStorage.setItem('blogLayout', 'grid');
        });
        
        listViewBtn.addEventListener('click', () => {
            applyLayout('list');
            localStorage.setItem('blogLayout', 'list');
        });
    }

    // AI Summarize Button Logic
    const aiSummarizeBtn = document.getElementById('aiSummarizeBtn');
    const contentField = document.getElementById('id_content');
    const excerptField = document.getElementById('id_excerpt');
    
    if (aiSummarizeBtn && contentField && excerptField) {
        aiSummarizeBtn.addEventListener('click', function() {
            const content = contentField.value;
            if (!content.trim()) {
                alert('Please write some content first before summarizing!');
                return;
            }
            
            // Add a glowing effect and change icon to indicate loading
            const originalHtml = this.innerHTML;
            this.innerHTML = '<span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Summarizing...';
            this.classList.add('disabled');
            
            const formData = new FormData();
            formData.append('content', content);
            // We need CSRF token for POST
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
            
            fetch('/api/ai/summarize/', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                    'X-CSRFToken': csrfToken
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.summary) {
                    excerptField.value = data.summary;
                    // Flash the excerpt field to show it was updated
                    excerptField.classList.add('is-valid');
                    setTimeout(() => excerptField.classList.remove('is-valid'), 2000);
                } else if (data.error) {
                    alert('Error: ' + data.error);
                }
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Failed to generate summary.');
            })
            .finally(() => {
                // Restore button state
                this.innerHTML = originalHtml;
                this.classList.remove('disabled');
            });
        });
    }

});
