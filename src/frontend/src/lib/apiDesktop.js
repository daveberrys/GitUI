export function getDesktopAPI() {
    if (window.pywebview) {
        return Promise.resolve(window.pywebview.api || window.pywebview);
    }

    return new Promise((resolve) => {
        window.addEventListener('pywebviewready', () => {
            resolve(window.pywebview?.api || window.pywebview || null);
        });
        
        setTimeout(() => {
            if (!window.pywebview) {
                resolve(null);
            }
        }, 2000);
    });
}
