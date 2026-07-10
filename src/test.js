// src/test.js - VULNERABLE CODE

// 🔴 VULNERABILITY 1: XSS (HIGH)
function showUserInput(input) {
    document.getElementById('output').innerHTML = input;
}

// 🔴 VULNERABILITY 2: eval (CRITICAL)
function runCode(code) {
    eval(code);
}

// 🔴 VULNERABILITY 3: Hardcoded Secret (HIGH)
const API_KEY = "sk-1234567890";
const JWT_SECRET = "mysecret";

// 🔴 VULNERABILITY 4: Insecure Random (MEDIUM)
const otp = Math.floor(Math.random() * 1000);

// 🔴 VULNERABILITY 5: DOM XSS (HIGH)
document.write(location.href);