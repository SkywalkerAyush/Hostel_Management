document.addEventListener('DOMContentLoaded', () => {
    const sidebar = document.getElementById('sidebar');
    const sidebarToggle = document.getElementById('sidebar-toggle');
    const userMenuButton = document.getElementById('user-menu-button');
    const userMenu = document.getElementById('user-menu');

    // --- Sidebar Toggle Functionality ---
    if (sidebarToggle && sidebar) {
        // Start with the sidebar visible on page load
        sidebar.classList.remove('hidden');

        sidebarToggle.addEventListener('click', () => {
            sidebar.classList.toggle('hidden');
        });
    }

    // --- User Menu Dropdown Functionality ---
    if (userMenuButton && userMenu) {
        userMenuButton.addEventListener('click', (event) => {
            userMenu.classList.toggle('hidden');
            event.stopPropagation();
        });

        window.addEventListener('click', (event) => {
            if (!userMenu.classList.contains('hidden') && !userMenuButton.contains(event.target)) {
                userMenu.classList.add('hidden');
            }
        });
    }
});
