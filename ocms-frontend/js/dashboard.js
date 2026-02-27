document.addEventListener('DOMContentLoaded', async () => {
    const token = localStorage.getItem('access_token');
    if (!token) { window.location.href = 'login.html'; return; }

    
    const base64Url = token.split('.')[1];
    const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
    const payload = JSON.parse(window.atob(base64));
    
    
    console.log("Token Payload:", payload);

    
    const displayName = payload.username || payload.name || payload.email || "Learner";
    
    document.getElementById('username-display').innerText = displayName;
    document.getElementById('welcome-text').innerText = `Hello, ${displayName}! ✨`;
    
    const roleBadge = document.getElementById('user-role-badge');
    roleBadge.innerText = payload.role.toUpperCase();

   
    if (payload.role === 'instructor') {
        document.getElementById('instructor-link').style.display = 'flex';
        roleBadge.style.background = '#fef3c7';
        roleBadge.style.color = '#92400e';
    }

    const headers = { 'Authorization': `Bearer ${token}` };

    
    try {
        const statsRes = await fetch('http://127.0.0.1:8000/api/courses/', { headers });
        const statsData = await statsRes.json();
        document.getElementById('avail-count').innerText = statsData.count || 0;
        
        
        const container = document.getElementById('course-container');
        container.innerHTML = '';
        
        const courses = statsData.results || statsData;
        courses.forEach(c => {
            container.innerHTML += `
                <div class="course-card">
                    <div style="height:160px; background: linear-gradient(45deg, #6366f1, #a855f7); position:relative;">
                        <span style="position:absolute; bottom:15px; left:15px;" class="badge">${c.level}</span>
                    </div>
                    <div class="course-info">
                        <h3>${c.title}</h3>
                        <p style="color:#64748b; font-size:14px;">${c.description.substring(0, 60)}...</p>
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-top:20px;">
                            <span style="font-weight:800; font-size:18px;">$${c.price}</span>
                            <button onclick="enroll(${c.id})" style="background:var(--dark); color:white; border:none; padding:8px 16px; border-radius:10px; cursor:pointer; font-weight:600;">Enroll Now</button>
                        </div>
                    </div>
                </div>
            `;
        });
    } catch (e) {
        console.error("Dashboard Load Error", e);
    }
});

function logout() {
    localStorage.clear();
    window.location.href = 'login.html';
}


async function enroll(courseId) {
    const token = localStorage.getItem('access_token');
    try {
        const res = await fetch('http://127.0.0.1:8000/api/enroll/', {
            method: 'POST',
            headers: { 
                'Authorization': `Bearer ${token}`,
                'Content-Type': 'application/json' 
            },
            body: JSON.stringify({ course_id: courseId })
        });
        if(res.ok) alert("Successfully Enrolled! Check 'My Learning'.");
        else alert("You are already enrolled or session expired.");
    } catch (e) {
        alert("Enrollment failed.");
    }
}