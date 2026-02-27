document.getElementById('registerForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const username = document.getElementById('username').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    const role = document.getElementById('role').value;
    
    const messageDiv = document.getElementById('message');
    const submitBtn = document.getElementById('submitBtn');

    submitBtn.innerText = "Creating Account...";
    submitBtn.disabled = true;

    try {
        const response = await fetch('http://127.0.0.1:8000/api/auth/register/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                username: username,
                email: email,
                password: password,
                role: role
            })
        });

        const data = await response.json();

        if (response.ok) {
            messageDiv.innerText = "Account created! Redirecting to login...";
            messageDiv.className = "success";
            messageDiv.style.display = "block";
            
            setTimeout(() => {
                window.location.href = 'login.html';
            }, 2000);
        } else {
           
            const errorMsg = data.email || data.username || "Registration failed. Try again.";
            messageDiv.innerText = errorMsg;
            messageDiv.className = "error";
            messageDiv.style.display = "block";
            submitBtn.innerText = "Create Account";
            submitBtn.disabled = false;
        }
    } catch (error) {
        messageDiv.innerText = "Server connection failed.";
        messageDiv.className = "error";
        messageDiv.style.display = "block";
        submitBtn.innerText = "Create Account";
        submitBtn.disabled = false;
    }
});