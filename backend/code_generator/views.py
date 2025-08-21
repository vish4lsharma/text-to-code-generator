import json
import time
import re
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

# In-memory storage
GENERATED_CODES = {}
CODE_COUNTER = 0

def generate_code_from_text(input_text):
    """
    Universal code generator that handles different project types
    """
    text_lower = input_text.lower()
    
    # Detect project type
    project_type = detect_project_type(input_text)
    
    # Extract basic info
    company_name = extract_company_name(input_text)
    color_scheme = extract_color_scheme(input_text)
    
    # Generate code based on project type
    if project_type == 'app':
        return generate_app_code(input_text, text_lower)
    elif project_type == 'portfolio':
        return generate_portfolio_code(input_text, company_name, color_scheme)
    elif project_type == 'restaurant':
        return generate_restaurant_code(input_text, company_name, color_scheme)
    elif project_type == 'weather':
        return generate_weather_app_code(input_text)
    elif project_type == 'calculator':
        return generate_calculator_code(input_text)
    elif project_type == 'todo':
        return generate_todo_app_code(input_text)
    else:
        return generate_business_website(input_text, company_name, color_scheme)

def detect_project_type(text):
    """Detect what type of project the user wants"""
    text_lower = text.lower()
    
    # App-specific keywords
    if any(word in text_lower for word in ['todo', 'task', 'checklist', 'to-do']):
        return 'todo'
    elif any(word in text_lower for word in ['calculator', 'calc', 'arithmetic', 'math']):
        return 'calculator'
    elif any(word in text_lower for word in ['weather', 'forecast', 'temperature', 'climate']):
        return 'weather'
    elif any(word in text_lower for word in ['portfolio', 'personal website', 'showcase', 'developer']):
        return 'portfolio'
    elif any(word in text_lower for word in ['restaurant', 'cafe', 'coffee', 'food', 'menu', 'dining']):
        return 'restaurant'
    elif any(word in text_lower for word in ['app', 'application', 'tool', 'utility']):
        return 'app'
    else:
        return 'business'

def generate_todo_app_code(input_text):
    """Generate a todo list application"""
    
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Todo List App</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
</head>
<body>
    <div class="container">
        <header class="app-header">
            <h1><i class="fas fa-tasks"></i> Todo List</h1>
            <p>Stay organized and productive</p>
        </header>
        
        <div class="todo-input">
            <input type="text" id="taskInput" placeholder="Add a new task..." maxlength="100">
            <button id="addBtn"><i class="fas fa-plus"></i> Add Task</button>
        </div>
        
        <div class="filter-buttons">
            <button class="filter-btn active" data-filter="all">All</button>
            <button class="filter-btn" data-filter="active">Active</button>
            <button class="filter-btn" data-filter="completed">Completed</button>
        </div>
        
        <div class="todo-stats">
            <span id="taskCount">0 tasks remaining</span>
            <button id="clearCompleted">Clear Completed</button>
        </div>
        
        <ul id="todoList" class="todo-list">
            <!-- Tasks will be added here dynamically -->
        </ul>
        
        <div class="empty-state" id="emptyState">
            <i class="fas fa-clipboard-list"></i>
            <h3>No tasks yet</h3>
            <p>Add a task above to get started!</p>
        </div>
    </div>
    <script src="script.js"></script>
</body>
</html>'''

    css = '''* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    min-height: 100vh;
    padding: 20px;
}

.container {
    max-width: 600px;
    margin: 0 auto;
    background: white;
    border-radius: 20px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.1);
    overflow: hidden;
}

.app-header {
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    color: white;
    padding: 30px;
    text-align: center;
}

.app-header h1 {
    font-size: 2.5rem;
    margin-bottom: 10px;
}

.app-header p {
    opacity: 0.9;
    font-size: 1.1rem;
}

.todo-input {
    padding: 30px;
    display: flex;
    gap: 15px;
}

#taskInput {
    flex: 1;
    padding: 15px;
    border: 2px solid #e5e7eb;
    border-radius: 10px;
    font-size: 16px;
    transition: border-color 0.3s;
}

#taskInput:focus {
    outline: none;
    border-color: #4f46e5;
}

#addBtn {
    background: #4f46e5;
    color: white;
    border: none;
    padding: 15px 25px;
    border-radius: 10px;
    cursor: pointer;
    font-weight: 600;
    transition: all 0.3s;
}

#addBtn:hover {
    background: #3730a3;
    transform: translateY(-2px);
}

.filter-buttons {
    display: flex;
    justify-content: center;
    gap: 10px;
    padding: 0 30px;
    margin-bottom: 20px;
}

.filter-btn {
    background: #f3f4f6;
    border: none;
    padding: 8px 16px;
    border-radius: 20px;
    cursor: pointer;
    transition: all 0.3s;
}

.filter-btn.active,
.filter-btn:hover {
    background: #4f46e5;
    color: white;
}

.todo-stats {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0 30px 20px;
    color: #6b7280;
}

#clearCompleted {
    background: none;
    border: none;
    color: #ef4444;
    cursor: pointer;
    font-size: 14px;
}

.todo-list {
    list-style: none;
    padding: 0 30px 30px;
    max-height: 400px;
    overflow-y: auto;
}

.todo-item {
    display: flex;
    align-items: center;
    gap: 15px;
    padding: 15px;
    margin-bottom: 10px;
    background: #f9fafb;
    border-radius: 10px;
    border-left: 4px solid #4f46e5;
    transition: all 0.3s;
    animation: slideIn 0.3s ease;
}

.todo-item:hover {
    transform: translateX(5px);
    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.todo-item.completed {
    opacity: 0.7;
    border-left-color: #10b981;
}

.todo-item.completed .todo-text {
    text-decoration: line-through;
    color: #6b7280;
}

.todo-checkbox {
    width: 20px;
    height: 20px;
    cursor: pointer;
}

.todo-text {
    flex: 1;
    font-size: 16px;
    word-break: break-word;
}

.delete-btn {
    background: #ef4444;
    color: white;
    border: none;
    padding: 8px 12px;
    border-radius: 6px;
    cursor: pointer;
    opacity: 0;
    transition: all 0.3s;
}

.todo-item:hover .delete-btn {
    opacity: 1;
}

.delete-btn:hover {
    background: #dc2626;
}

.empty-state {
    text-align: center;
    padding: 50px 30px;
    color: #6b7280;
    display: none;
}

.empty-state.show {
    display: block;
}

.empty-state i {
    font-size: 4rem;
    margin-bottom: 20px;
    opacity: 0.5;
}

.empty-state h3 {
    font-size: 1.5rem;
    margin-bottom: 10px;
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(-10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 768px) {
    .container {
        margin: 0;
        border-radius: 0;
        min-height: 100vh;
    }
    
    .todo-input {
        flex-direction: column;
        padding: 20px;
    }
    
    .filter-buttons,
    .todo-stats,
    .todo-list {
        padding: 0 20px 20px;
    }
}'''

    js = '''class TodoApp {
    constructor() {
        this.tasks = [];
        this.filter = 'all';
        this.init();
    }
    
    init() {
        this.bindEvents();
        this.loadTasks();
        this.render();
    }
    
    bindEvents() {
        const addBtn = document.getElementById('addBtn');
        const taskInput = document.getElementById('taskInput');
        const filterBtns = document.querySelectorAll('.filter-btn');
        const clearBtn = document.getElementById('clearCompleted');
        
        addBtn.addEventListener('click', () => this.addTask());
        taskInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.addTask();
        });
        
        filterBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                this.setFilter(e.target.dataset.filter);
            });
        });
        
        clearBtn.addEventListener('click', () => this.clearCompleted());
    }
    
    addTask() {
        const input = document.getElementById('taskInput');
        const text = input.value.trim();
        
        if (text === '') {
            alert('Please enter a task!');
            return;
        }
        
        const task = {
            id: Date.now(),
            text: text,
            completed: false,
            createdAt: new Date()
        };
        
        this.tasks.unshift(task);
        input.value = '';
        this.saveTasks();
        this.render();
    }
    
    toggleTask(id) {
        const task = this.tasks.find(t => t.id === id);
        if (task) {
            task.completed = !task.completed;
            this.saveTasks();
            this.render();
        }
    }
    
    deleteTask(id) {
        if (confirm('Are you sure you want to delete this task?')) {
            this.tasks = this.tasks.filter(t => t.id !== id);
            this.saveTasks();
            this.render();
        }
    }
    
    setFilter(filter) {
        this.filter = filter;
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.classList.toggle('active', btn.dataset.filter === filter);
        });
        this.render();
    }
    
    clearCompleted() {
        const completedCount = this.tasks.filter(t => t.completed).length;
        if (completedCount === 0) {
            alert('No completed tasks to clear!');
            return;
        }
        
        if (confirm(`Delete ${completedCount} completed task(s)?`)) {
            this.tasks = this.tasks.filter(t => !t.completed);
            this.saveTasks();
            this.render();
        }
    }
    
    getFilteredTasks() {
        switch (this.filter) {
            case 'active':
                return this.tasks.filter(t => !t.completed);
            case 'completed':
                return this.tasks.filter(t => t.completed);
            default:
                return this.tasks;
        }
    }
    
    render() {
        const todoList = document.getElementById('todoList');
        const emptyState = document.getElementById('emptyState');
        const taskCount = document.getElementById('taskCount');
        
        const filteredTasks = this.getFilteredTasks();
        const activeTasks = this.tasks.filter(t => !t.completed).length;
        
        // Update task count
        taskCount.textContent = `${activeTasks} task${activeTasks !== 1 ? 's' : ''} remaining`;
        
        // Show/hide empty state
        if (filteredTasks.length === 0) {
            todoList.style.display = 'none';
            emptyState.classList.add('show');
        } else {
            todoList.style.display = 'block';
            emptyState.classList.remove('show');
        }
        
        // Render tasks
        todoList.innerHTML = filteredTasks.map(task => `
            <li class="todo-item ${task.completed ? 'completed' : ''}">
                <input type="checkbox" class="todo-checkbox" 
                       ${task.completed ? 'checked' : ''} 
                       onchange="todoApp.toggleTask(${task.id})">
                <span class="todo-text">${task.text}</span>
                <button class="delete-btn" onclick="todoApp.deleteTask(${task.id})">
                    <i class="fas fa-trash"></i>
                </button>
            </li>
        `).join('');
    }
    
    saveTasks() {
        localStorage.setItem('todoTasks', JSON.stringify(this.tasks));
    }
    
    loadTasks() {
        const saved = localStorage.getItem('todoTasks');
        if (saved) {
            this.tasks = JSON.parse(saved);
        }
    }
}

// Initialize the app
const todoApp = new TodoApp();

// Welcome message
console.log('Todo App loaded successfully! Stay productive! 📝');'''

    return {'html': html, 'css': css, 'js': js}

def generate_calculator_code(input_text):
    """Generate a calculator application"""
    
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Calculator App</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <div class="calculator">
            <div class="display">
                <div class="previous-operand" id="previousOperand"></div>
                <div class="current-operand" id="currentOperand">0</div>
            </div>
            
            <div class="buttons">
                <button class="btn btn-clear span-two" onclick="calculator.clear()">Clear</button>
                <button class="btn btn-operator" onclick="calculator.delete()">⌫</button>
                <button class="btn btn-operator" onclick="calculator.appendOperator('÷')">÷</button>
                
                <button class="btn btn-number" onclick="calculator.appendNumber('7')">7</button>
                <button class="btn btn-number" onclick="calculator.appendNumber('8')">8</button>
                <button class="btn btn-number" onclick="calculator.appendNumber('9')">9</button>
                <button class="btn btn-operator" onclick="calculator.appendOperator('×')">×</button>
                
                <button class="btn btn-number" onclick="calculator.appendNumber('4')">4</button>
                <button class="btn btn-number" onclick="calculator.appendNumber('5')">5</button>
                <button class="btn btn-number" onclick="calculator.appendNumber('6')">6</button>
                <button class="btn btn-operator" onclick="calculator.appendOperator('-')">-</button>
                
                <button class="btn btn-number" onclick="calculator.appendNumber('1')">1</button>
                <button class="btn btn-number" onclick="calculator.appendNumber('2')">2</button>
                <button class="btn btn-number" onclick="calculator.appendNumber('3')">3</button>
                <button class="btn btn-operator" onclick="calculator.appendOperator('+')">+</button>
                
                <button class="btn btn-number span-two" onclick="calculator.appendNumber('0')">0</button>
                <button class="btn btn-number" onclick="calculator.appendNumber('.')">.</button>
                <button class="btn btn-equals" onclick="calculator.compute()">=</button>
            </div>
        </div>
        
        <div class="history">
            <h3>History</h3>
            <div id="historyList">
                <p class="no-history">No calculations yet</p>
            </div>
            <button class="clear-history" onclick="calculator.clearHistory()">Clear History</button>
        </div>
    </div>
    <script src="script.js"></script>
</body>
</html>'''

    css = '''* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 20px;
}

.container {
    display: flex;
    gap: 30px;
    align-items: flex-start;
}

.calculator {
    background: white;
    border-radius: 20px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.2);
    overflow: hidden;
    width: 350px;
}

.display {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 30px;
    text-align: right;
    min-height: 120px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
}

.previous-operand {
    font-size: 1.2rem;
    opacity: 0.7;
    margin-bottom: 10px;
    min-height: 25px;
}

.current-operand {
    font-size: 2.5rem;
    font-weight: bold;
    word-break: break-all;
}

.buttons {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1px;
    background: #e5e7eb;
}

.btn {
    border: none;
    background: white;
    font-size: 1.5rem;
    font-weight: 600;
    padding: 25px;
    cursor: pointer;
    transition: all 0.2s;
    border-radius: 0;
}

.btn:hover {
    background: #f3f4f6;
    transform: scale(0.98);
}

.btn:active {
    transform: scale(0.95);
}

.btn-number {
    background: #ffffff;
    color: #333;
}

.btn-operator {
    background: #f97316;
    color: white;
}

.btn-operator:hover {
    background: #ea580c;
}

.btn-equals {
    background: #10b981;
    color: white;
}

.btn-equals:hover {
    background: #059669;
}

.btn-clear {
    background: #ef4444;
    color: white;
}

.btn-clear:hover {
    background: #dc2626;
}

.span-two {
    grid-column: span 2;
}

.history {
    background: white;
    border-radius: 20px;
    box-shadow: 0 20px 40px rgba(0,0,0,0.2);
    padding: 30px;
    width: 300px;
    max-height: 500px;
    display: flex;
    flex-direction: column;
}

.history h3 {
    color: #333;
    margin-bottom: 20px;
    text-align: center;
    font-size: 1.5rem;
}

#historyList {
    flex: 1;
    overflow-y: auto;
    margin-bottom: 20px;
}

.history-item {
    background: #f8fafc;
    padding: 15px;
    margin-bottom: 10px;
    border-radius: 10px;
    border-left: 4px solid #667eea;
    animation: slideIn 0.3s ease;
}

.history-calculation {
    font-size: 1.1rem;
    color: #4b5563;
    margin-bottom: 5px;
}

.history-result {
    font-size: 1.3rem;
    font-weight: bold;
    color: #1f2937;
}

.no-history {
    text-align: center;
    color: #9ca3af;
    font-style: italic;
    padding: 50px 20px;
}

.clear-history {
    background: #ef4444;
    color: white;
    border: none;
    padding: 12px;
    border-radius: 10px;
    cursor: pointer;
    font-weight: 600;
    transition: background 0.3s;
}

.clear-history:hover {
    background: #dc2626;
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(-10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@media (max-width: 768px) {
    .container {
        flex-direction: column;
        align-items: center;
    }
    
    .calculator,
    .history {
        width: 100%;
        max-width: 350px;
    }
    
    .btn {
        padding: 20px;
        font-size: 1.3rem;
    }
}'''

    js = '''class Calculator {
    constructor() {
        this.previousOperand = '';
        this.currentOperand = '0';
        this.operator = null;
        this.shouldResetDisplay = false;
        this.history = this.loadHistory();
        this.updateDisplay();
        this.updateHistory();
    }
    
    appendNumber(number) {
        if (this.shouldResetDisplay) {
            this.currentOperand = '';
            this.shouldResetDisplay = false;
        }
        
        if (number === '.' && this.currentOperand.includes('.')) return;
        if (this.currentOperand === '0' && number !== '.') {
            this.currentOperand = number;
        } else {
            this.currentOperand += number;
        }
        
        this.updateDisplay();
    }
    
    appendOperator(operator) {
        if (this.operator !== null) this.compute();
        
        this.operator = operator;
        this.previousOperand = this.currentOperand;
        this.shouldResetDisplay = true;
        this.updateDisplay();
    }
    
    compute() {
        if (this.operator === null || this.shouldResetDisplay) return;
        
        const prev = parseFloat(this.previousOperand);
        const current = parseFloat(this.currentOperand);
        
        if (isNaN(prev) || isNaN(current)) return;
        
        let result;
        const calculation = `${prev} ${this.operator} ${current}`;
        
        switch (this.operator) {
            case '+':
                result = prev + current;
                break;
            case '-':
                result = prev - current;
                break;
            case '×':
                result = prev * current;
                break;
            case '÷':
                if (current === 0) {
                    alert('Cannot divide by zero!');
                    return;
                }
                result = prev / current;
                break;
            default:
                return;
        }
        
        // Round to avoid floating point precision issues
        result = Math.round((result + Number.EPSILON) * 100000000) / 100000000;
        
        // Add to history
        this.addToHistory(calculation, result);
        
        this.currentOperand = result.toString();
        this.operator = null;
        this.previousOperand = '';
        this.shouldResetDisplay = true;
        this.updateDisplay();
    }
    
    clear() {
        this.currentOperand = '0';
        this.previousOperand = '';
        this.operator = null;
        this.shouldResetDisplay = false;
        this.updateDisplay();
    }
    
    delete() {
        if (this.shouldResetDisplay) return;
        
        if (this.currentOperand.length === 1) {
            this.currentOperand = '0';
        } else {
            this.currentOperand = this.currentOperand.slice(0, -1);
        }
        
        this.updateDisplay();
    }
    
    updateDisplay() {
        const currentElement = document.getElementById('currentOperand');
        const previousElement = document.getElementById('previousOperand');
        
        currentElement.textContent = this.formatNumber(this.currentOperand);
        
        if (this.operator != null) {
            previousElement.textContent = `${this.formatNumber(this.previousOperand)} ${this.operator}`;
        } else {
            previousElement.textContent = '';
        }
    }
    
    formatNumber(number) {
        const stringNumber = number.toString();
        const integerDigits = parseFloat(stringNumber.split('.')[0]);
        const decimalDigits = stringNumber.split('.')[1];
        
        let integerDisplay;
        if (isNaN(integerDigits)) {
            integerDisplay = '';
        } else {
            integerDisplay = integerDigits.toLocaleString('en', {
                maximumFractionDigits: 0
            });
        }
        
        if (decimalDigits != null) {
            return `${integerDisplay}.${decimalDigits}`;
        } else {
            return integerDisplay;
        }
    }
    
    addToHistory(calculation, result) {
        const historyItem = {
            calculation,
            result,
            timestamp: new Date().toLocaleTimeString()
        };
        
        this.history.unshift(historyItem);
        
        // Keep only last 10 calculations
        if (this.history.length > 10) {
            this.history = this.history.slice(0, 10);
        }
        
        this.saveHistory();
        this.updateHistory();
    }
    
    updateHistory() {
        const historyList = document.getElementById('historyList');
        
        if (this.history.length === 0) {
            historyList.innerHTML = '<p class="no-history">No calculations yet</p>';
            return;
        }
        
        historyList.innerHTML = this.history.map(item => `
            <div class="history-item">
                <div class="history-calculation">${item.calculation}</div>
                <div class="history-result">= ${this.formatNumber(item.result.toString())}</div>
            </div>
        `).join('');
    }
    
    clearHistory() {
        if (this.history.length === 0) {
            alert('History is already empty!');
            return;
        }
        
        if (confirm('Clear all calculation history?')) {
            this.history = [];
            this.saveHistory();
            this.updateHistory();
        }
    }
    
    saveHistory() {
        localStorage.setItem('calculatorHistory', JSON.stringify(this.history));
    }
    
    loadHistory() {
        const saved = localStorage.getItem('calculatorHistory');
        return saved ? JSON.parse(saved) : [];
    }
}

// Initialize calculator
const calculator = new Calculator();

// Keyboard support
document.addEventListener('keydown', (e) => {
    if (e.key >= '0' && e.key <= '9' || e.key === '.') {
        calculator.appendNumber(e.key);
    } else if (e.key === '+' || e.key === '-') {
        calculator.appendOperator(e.key);
    } else if (e.key === '*') {
        calculator.appendOperator('×');
    } else if (e.key === '/') {
        e.preventDefault();
        calculator.appendOperator('÷');
    } else if (e.key === 'Enter' || e.key === '=') {
        calculator.compute();
    } else if (e.key === 'Escape') {
        calculator.clear();
    } else if (e.key === 'Backspace') {
        calculator.delete();
    }
});

console.log('Calculator loaded! Use keyboard or click buttons to calculate.');'''

    return {'html': html, 'css': css, 'js': js}

def generate_weather_app_code(input_text):
    """Generate a weather application interface"""
    
    html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Weather App</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
</head>
<body>
    <div class="container">
        <div class="weather-app">
            <header class="app-header">
                <h1><i class="fas fa-cloud-sun"></i> Weather App</h1>
                <div class="search-container">
                    <input type="text" id="cityInput" placeholder="Enter city name..." maxlength="50">
                    <button id="searchBtn"><i class="fas fa-search"></i></button>
                    <button id="locationBtn" title="Use current location"><i class="fas fa-crosshairs"></i></button>
                </div>
            </header>
            
            <div class="current-weather" id="currentWeather">
                <div class="location">
                    <h2 id="cityName">New York, NY</h2>
                    <p id="currentDate"></p>
                </div>
                
                <div class="weather-main">
                    <div class="temperature">
                        <span id="currentTemp">22°</span>
                        <div class="weather-icon">
                            <i class="fas fa-sun" id="weatherIcon"></i>
                        </div>
                    </div>
                    <div class="weather-description">
                        <p id="weatherDesc">Sunny</p>
                        <p id="feelsLike">Feels like 25°</p>
                    </div>
                </div>
                
                <div class="weather-details">
                    <div class="detail-item">
                        <i class="fas fa-eye"></i>
                        <span>Visibility</span>
                        <span id="visibility">10 km</span>
                    </div>
                    <div class="detail-item">
                        <i class="fas fa-tint"></i>
                        <span>Humidity</span>
                        <span id="humidity">65%</span>
                    </div>
                    <div class="detail-item">
                        <i class="fas fa-wind"></i>
                        <span>Wind</span>
                        <span id="windSpeed">15 km/h</span>
                    </div>
                    <div class="detail-item">
                        <i class="fas fa-thermometer-half"></i>
                        <span>Pressure</span>
                        <span id="pressure">1013 hPa</span>
                    </div>
                </div>
            </div>
            
            <div class="forecast-section">
                <h3>5-Day Forecast</h3>
                <div class="forecast-container" id="forecastContainer">
                    <div class="forecast-item">
                        <div class="forecast-day">Today</div>
                        <div class="forecast-icon"><i class="fas fa-sun"></i></div>
                        <div class="forecast-temps">
                            <span class="high">25°</span>
                            <span class="low">18°</span>
                        </div>
                    </div>
                    <div class="forecast-item">
                        <div class="forecast-day">Tomorrow</div>
                        <div class="forecast-icon"><i class="fas fa-cloud-rain"></i></div>
                        <div class="forecast-temps">
                            <span class="high">20°</span>
                            <span class="low">15°</span>
                        </div>
                    </div>
                    <div class="forecast-item">
                        <div class="forecast-day">Wednesday</div>
                        <div class="forecast-icon"><i class="fas fa-cloud"></i></div>
                        <div class="forecast-temps">
                            <span class="high">23°</span>
                            <span class="low">16°</span>
                        </div>
                    </div>
                    <div class="forecast-item">
                        <div class="forecast-day">Thursday</div>
                        <div class="forecast-icon"><i class="fas fa-cloud-sun"></i></div>
                        <div class="forecast-temps">
                            <span class="high">26°</span>
                            <span class="low">19°</span>
                        </div>
                    </div>
                    <div class="forecast-item">
                        <div class="forecast-day">Friday</div>
                        <div class="forecast-icon"><i class="fas fa-sun"></i></div>
                        <div class="forecast-temps">
                            <span class="high">28°</span>
                            <span class="low">21°</span>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="loading" id="loading">
                <div class="spinner"></div>
                <p>Loading weather data...</p>
            </div>
            
            <div class="error-message" id="errorMessage">
                <i class="fas fa-exclamation-triangle"></i>
                <p>City not found. Please try again.</p>
            </div>
        </div>
    </div>
    <script src="script.js"></script>
</body>
</html>'''

    css = '''* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background: linear-gradient(135deg, #74b9ff 0%, #0984e3 100%);
    min-height: 100vh;
    padding: 20px;
}

.container {
    max-width: 800px;
    margin: 0 auto;
}

.weather-app {
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(10px);
    border-radius: 25px;
    box-shadow: 0 25px 50px rgba(0,0,0,0.2);
    overflow: hidden;
}

.app-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 30px;
    text-align: center;
}

.app-header h1 {
    font-size: 2.5rem;
    margin-bottom: 25px;
}

.search-container {
    display: flex;
    max-width: 500px;
    margin: 0 auto;
    gap: 10px;
}

#cityInput {
    flex: 1;
    padding: 15px 20px;
    border: none;
    border-radius: 25px;
    font-size: 16px;
    outline: none;
    background: rgba(255, 255, 255, 0.9);
    transition: all 0.3s;
}

#cityInput:focus {
    background: white;
    transform: scale(1.02);
}

#searchBtn,
#locationBtn {
    background: rgba(255, 255, 255, 0.2);
    border: 2px solid rgba(255, 255, 255, 0.3);
    color: white;
    padding: 15px 20px;
    border-radius: 25px;
    cursor: pointer;
    transition: all 0.3s;
}

#searchBtn:hover,
#locationBtn:hover {
    background: rgba(255, 255, 255, 0.3);
    transform: scale(1.05);
}

.current-weather {
    padding: 40px;
}

.location {
    text-align: center;
    margin-bottom: 30px;
}

#cityName {
    font-size: 2rem;
    color: #2d3436;
    margin-bottom: 5px;
}

#currentDate {
    color: #636e72;
    font-size: 1.1rem;
}

.weather-main {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 40px;
    margin-bottom: 40px;
}

.temperature {
    display: flex;
    align-items: center;
    gap: 20px;
}

#currentTemp {
    font-size: 5rem;
    font-weight: bold;
    color: #2d3436;
}

.weather-icon {
    font-size: 4rem;
    color: #fdcb6e;
}

.weather-description {
    text-align: center;
}

#weatherDesc {
    font-size: 1.5rem;
    color: #2d3436;
    margin-bottom: 10px;
    text-transform: capitalize;
}

#feelsLike {
    color: #636e72;
    font-size: 1.1rem;
}

.weather-details {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 20px;
    background: rgba(116, 185, 255, 0.1);
    padding: 25px;
    border-radius: 20px;
}

.detail-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    padding: 15px;
    background: white;
    border-radius: 15px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
}

.detail-item i {
    font-size: 1.5rem;
    color: #0984e3;
}

.detail-item span:nth-child(2) {
    color: #636e72;
    font-size: 0.9rem;
}

.detail-item span:nth-child(3) {
    font-weight: bold;
    color: #2d3436;
    font-size: 1.1rem;
}

.forecast-section {
    background: rgba(116, 185, 255, 0.1);
    padding: 40px;
}

.forecast-section h3 {
    text-align: center;
    font-size: 1.5rem;
    color: #2d3436;
    margin-bottom: 30px;
}

.forecast-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
    gap: 15px;
}

.forecast-item {
    background: white;
    padding: 25px 15px;
    border-radius: 20px;
    text-align: center;
    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    transition: transform 0.3s;
}

.forecast-item:hover {
    transform: translateY(-5px);
}

.forecast-day {
    font-weight: 600;
    color: #2d3436;
    margin-bottom: 15px;
    font-size: 0.9rem;
}

.forecast-icon {
    font-size: 2rem;
    color: #fdcb6e;
    margin-bottom: 15px;
}

.forecast-temps {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.high {
    font-weight: bold;
    color: #2d3436;
    font-size: 1.1rem;
}

.low {
    color: #636e72;
    font-size: 1rem;
}

.loading {
    display: none;
    text-align: center;
    padding: 60px;
    color: #636e72;
}

.loading.show {
    display: block;
}

.spinner {
    width: 50px;
    height: 50px;
    border: 4px solid #e17055;
    border-top: 4px solid #fdcb6e;
    border-radius: 50%;
    animation: spin 1s linear infinite;
    margin: 0 auto 20px;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

.error-message {
    display: none;
    text-align: center;
    padding: 40px;
    color: #d63031;
}

.error-message.show {
    display: block;
}

.error-message i {
    font-size: 3rem;
    margin-bottom: 15px;
}

@media (max-width: 768px) {
    .weather-main {
        flex-direction: column;
        gap: 20px;
    }
    
    .temperature {
        flex-direction: column;
        gap: 10px;
    }
    
    #currentTemp {
        font-size: 4rem;
    }
    
    .weather-details {
        grid-template-columns: repeat(2, 1fr);
    }
    
    .search-container {
        flex-direction: column;
    }
}'''

    js = '''class WeatherApp {
    constructor() {
        this.init();
        this.updateDateTime();
        setInterval(() => this.updateDateTime(), 60000); // Update every minute
    }
    
    init() {
        this.bindEvents();
        this.loadDefaultWeather();
    }
    
    bindEvents() {
        const searchBtn = document.getElementById('searchBtn');
        const locationBtn = document.getElementById('locationBtn');
        const cityInput = document.getElementById('cityInput');
        
        searchBtn.addEventListener('click', () => this.searchWeather());
        locationBtn.addEventListener('click', () => this.getCurrentLocation());
        
        cityInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.searchWeather();
        });
    }
    
    updateDateTime() {
        const now = new Date();
        const options = {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        };
        document.getElementById('currentDate').textContent = now.toLocaleDateString('en-US', options);
    }
    
    searchWeather() {
        const cityInput = document.getElementById('cityInput');
        const city = cityInput.value.trim();
        
        if (!city) {
            alert('Please enter a city name!');
            return;
        }
        
        this.showLoading();
        this.simulateWeatherFetch(city);
    }
    
    getCurrentLocation() {
        if (!navigator.geolocation) {
            alert('Geolocation is not supported by this browser.');
            return;
        }
        
        this.showLoading();
        
        navigator.geolocation.getCurrentPosition(
            (position) => {
                // Simulate reverse geocoding
                const cities = ['New York', 'London', 'Tokyo', 'Paris', 'Sydney'];
                const randomCity = cities[Math.floor(Math.random() * cities.length)];
                this.simulateWeatherFetch(randomCity + ' (Your Location)');
            },
            () => {
                this.showError('Unable to retrieve your location.');
            }
        );
    }
    
    simulateWeatherFetch(city) {
        // Simulate API call delay
        setTimeout(() => {
            this.hideLoading();
            this.updateWeatherDisplay(city);
            this.updateForecast();
        }, 1500);
    }
    
    updateWeatherDisplay(city) {
        // Generate random but realistic weather data
        const temperatures = [15, 18, 22, 25, 28, 20, 12];
        const conditions = [
            { desc: 'Sunny', icon: 'fas fa-sun', color: '#fdcb6e' },
            { desc: 'Partly Cloudy', icon: 'fas fa-cloud-sun', color: '#74b9ff' },
            { desc: 'Cloudy', icon: 'fas fa-cloud', color: '#a29bfe' },
            { desc: 'Rainy', icon: 'fas fa-cloud-rain', color: '#6c5ce7' },
            { desc: 'Stormy', icon: 'fas fa-bolt', color: '#fd79a8' }
        ];
        
        const currentTemp = temperatures[Math.floor(Math.random() * temperatures.length)];
        const condition = conditions[Math.floor(Math.random() * conditions.length)];
        const feelsLike = currentTemp + Math.floor(Math.random() * 6) - 3;
        
        // Update display
        document.getElementById('cityName').textContent = city;
        document.getElementById('currentTemp').textContent = currentTemp + '°';
        document.getElementById('weatherDesc').textContent = condition.desc;
        document.getElementById('feelsLike').textContent = `Feels like ${feelsLike}°`;
        
        const weatherIcon = document.getElementById('weatherIcon');
        weatherIcon.className = condition.icon;
        weatherIcon.style.color = condition.color;
        
        // Update details with random realistic values
        document.getElementById('visibility').textContent = (Math.random() * 10 + 5).toFixed(1) + ' km';
        document.getElementById('humidity').textContent = Math.floor(Math.random() * 40 + 40) + '%';
        document.getElementById('windSpeed').textContent = Math.floor(Math.random() * 20 + 5) + ' km/h';
        document.getElementById('pressure').textContent = Math.floor(Math.random() * 50 + 1000) + ' hPa';
        
        // Clear input
        document.getElementById('cityInput').value = '';
    }
    
    updateForecast() {
        const forecastItems = document.querySelectorAll('.forecast-item');
        const conditions = [
            { icon: 'fas fa-sun', color: '#fdcb6e' },
            { icon: 'fas fa-cloud-sun', color: '#74b9ff' },
            { icon: 'fas fa-cloud', color: '#a29bfe' },
            { icon: 'fas fa-cloud-rain', color: '#6c5ce7' }
        ];
        
        forecastItems.forEach((item, index) => {
            const condition = conditions[Math.floor(Math.random() * conditions.length)];
            const high = Math.floor(Math.random() * 15 + 20);
            const low = high - Math.floor(Math.random() * 10 + 5);
            
            const icon = item.querySelector('.forecast-icon i');
            const temps = item.querySelectorAll('.forecast-temps span');
            
            icon.className = condition.icon;
            icon.style.color = condition.color;
            temps[0].textContent = high + '°';
            temps[1].textContent = low + '°';
        });
    }
    
    loadDefaultWeather() {
        this.updateWeatherDisplay('New York, NY');
        this.updateForecast();
    }
    
    showLoading() {
        document.getElementById('loading').classList.add('show');
        document.getElementById('currentWeather').style.display = 'none';
        document.querySelector('.forecast-section').style.display = 'none';
        document.getElementById('errorMessage').classList.remove('show');
    }
    
    hideLoading() {
        document.getElementById('loading').classList.remove('show');
        document.getElementById('currentWeather').style.display = 'block';
        document.querySelector('.forecast-section').style.display = 'block';
    }
    
    showError(message) {
        document.getElementById('loading').classList.remove('show');
        document.getElementById('currentWeather').style.display = 'none';
        document.querySelector('.forecast-section').style.display = 'none';
        
        const errorElement = document.getElementById('errorMessage');
        errorElement.querySelector('p').textContent = message;
        errorElement.classList.add('show');
    }
}

// Initialize the weather app
const weatherApp = new WeatherApp();

console.log('Weather App loaded! 🌤️ Try searching for different cities!');'''

    return {'html': html, 'css': css, 'js': js}

def generate_portfolio_code(input_text, company_name, color_scheme):
    """Generate a portfolio website"""
    
    primary = color_scheme.get('primary', '#667eea')
    secondary = color_scheme.get('secondary', '#764ba2')
    
    # Extract developer name from input
    name_match = re.search(r'(?:for|of|by)\s+([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)', input_text)
    dev_name = name_match.group(1) if name_match else "Alex Developer"
    
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{dev_name} - Portfolio</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-logo">{dev_name}</div>
            <ul class="nav-menu">
                <li><a href="#home">Home</a></li>
                <li><a href="#about">About</a></li>
                <li><a href="#skills">Skills</a></li>
                <li><a href="#projects">Projects</a></li>
                <li><a href="#contact">Contact</a></li>
            </ul>
        </div>
    </nav>

    <section class="hero" id="home">
        <div class="hero-content">
            <h1>Hi, I'm <span class="highlight">{dev_name}</span></h1>
            <h2>Full Stack Developer</h2>
            <p>I create amazing web experiences with modern technologies</p>
            <div class="hero-buttons">
                <a href="#projects" class="btn btn-primary">View My Work</a>
                <a href="#contact" class="btn btn-secondary">Get In Touch</a>
            </div>
        </div>
        <div class="hero-image">
            <div class="profile-circle">
                <i class="fas fa-user"></i>
            </div>
        </div>
    </section>

    <section class="about" id="about">
        <div class="container">
            <h2 class="section-title">About Me</h2>
            <div class="about-content">
                <div class="about-text">
                    <p>I'm a passionate full-stack developer with expertise in modern web technologies. I love creating digital experiences that are not only functional but also beautiful and user-friendly.</p>
                    <p>With a strong background in both frontend and backend development, I bring ideas to life through clean, efficient code and thoughtful design.</p>
                    <div class="about-stats">
                        <div class="stat">
                            <h3>50+</h3>
                            <p>Projects Completed</p>
                        </div>
                        <div class="stat">
                            <h3>3+</h3>
                            <p>Years Experience</p>
                        </div>
                        <div class="stat">
                            <h3>100%</h3>
                            <p>Client Satisfaction</p>
                        </div>
                    </div>
                </div>
                <div class="about-image">
                    <div class="image-placeholder">
                        <i class="fas fa-code"></i>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <section class="skills" id="skills">
        <div class="container">
            <h2 class="section-title">My Skills</h2>
            <div class="skills-grid">
                <div class="skill-category">
                    <h3>Frontend</h3>
                    <div class="skill-list">
                        <div class="skill-item">
                            <span>React</span>
                            <div class="skill-bar">
                                <div class="skill-progress" style="width: 90%"></div>
                            </div>
                        </div>
                        <div class="skill-item">
                            <span>JavaScript</span>
                            <div class="skill-bar">
                                <div class="skill-progress" style="width: 85%"></div>
                            </div>
                        </div>
                        <div class="skill-item">
                            <span>CSS/SCSS</span>
                            <div class="skill-bar">
                                <div class="skill-progress" style="width: 88%"></div>
                            </div>
                        </div>
                    </div>
                </div>
                <div class="skill-category">
                    <h3>Backend</h3>
                    <div class="skill-list">
                        <div class="skill-item">
                            <span>Node.js</span>
                            <div class="skill-bar">
                                <div class="skill-progress" style="width: 80%"></div>
                            </div>
                        </div>
                        <div class="skill-item">
                            <span>Python</span>
                            <div class="skill-bar">
                                <div class="skill-progress" style="width: 75%"></div>
                            </div>
                        </div>
                        <div class="skill-item">
                            <span>MongoDB</span>
                            <div class="skill-bar">
                                <div class="skill-progress" style="width: 70%"></div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <section class="projects" id="projects">
        <div class="container">
            <h2 class="section-title">My Projects</h2>
            <div class="projects-grid">
                <div class="project-card">
                    <div class="project-image">
                        <i class="fas fa-shopping-cart"></i>
                    </div>
                    <div class="project-content">
                        <h3>E-Commerce Platform</h3>
                        <p>A full-featured online store with payment integration and admin dashboard.</p>
                        <div class="project-tech">
                            <span>React</span>
                            <span>Node.js</span>
                            <span>MongoDB</span>
                        </div>
                        <div class="project-links">
                            <a href="#" class="project-link">Live Demo</a>
                            <a href="#" class="project-link">GitHub</a>
                        </div>
                    </div>
                </div>
                <div class="project-card">
                    <div class="project-image">
                        <i class="fas fa-tasks"></i>
                    </div>
                    <div class="project-content">
                        <h3>Task Management App</h3>
                        <p>A collaborative project management tool with real-time updates.</p>
                        <div class="project-tech">
                            <span>Vue.js</span>
                            <span>Firebase</span>
                            <span>CSS3</span>
                        </div>
                        <div class="project-links">
                            <a href="#" class="project-link">Live Demo</a>
                            <a href="#" class="project-link">GitHub</a>
                        </div>
                    </div>
                </div>
                <div class="project-card">
                    <div class="project-image">
                        <i class="fas fa-chart-line"></i>
                    </div>
                    <div class="project-content">
                        <h3>Analytics Dashboard</h3>
                        <p>A comprehensive data visualization dashboard with interactive charts.</p>
                        <div class="project-tech">
                            <span>React</span>
                            <span>D3.js</span>
                            <span>Express</span>
                        </div>
                        <div class="project-links">
                            <a href="#" class="project-link">Live Demo</a>
                            <a href="#" class="project-link">GitHub</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <section class="contact" id="contact">
        <div class="container">
            <h2 class="section-title">Get In Touch</h2>
            <div class="contact-content">
                <div class="contact-info">
                    <div class="contact-item">
                        <i class="fas fa-envelope"></i>
                        <div>
                            <h4>Email</h4>
                            <p>{dev_name.lower().replace(' ', '.')}@email.com</p>
                        </div>
                    </div>
                    <div class="contact-item">
                        <i class="fas fa-phone"></i>
                        <div>
                            <h4>Phone</h4>
                            <p>+1 (555) 123-4567</p>
                        </div>
                    </div>
                    <div class="contact-item">
                        <i class="fas fa-map-marker-alt"></i>
                        <div>
                            <h4>Location</h4>
                            <p>San Francisco, CA</p>
                        </div>
                    </div>
                    <div class="social-links">
                        <a href="#"><i class="fab fa-github"></i></a>
                        <a href="#"><i class="fab fa-linkedin"></i></a>
                        <a href="#"><i class="fab fa-twitter"></i></a>
                    </div>
                </div>
                <form class="contact-form">
                    <div class="form-row">
                        <div class="form-group">
                            <input type="text" placeholder="Your Name" required>
                        </div>
                        <div class="form-group">
                            <input type="email" placeholder="Your Email" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <input type="text" placeholder="Subject" required>
                    </div>
                    <div class="form-group">
                        <textarea placeholder="Your Message" required></textarea>
                    </div>
                    <button type="submit" class="btn btn-primary">Send Message</button>
                </form>
            </div>
        </div>
    </section>

    <footer class="footer">
        <div class="container">
            <p>&copy; 2024 {dev_name}. All rights reserved.</p>
        </div>
    </footer>

    <script src="script.js"></script>
</body>
</html>'''

    css = f'''* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

body {{
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: #333;
    overflow-x: hidden;
}}

.container {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}}

/* Navigation */
.navbar {{
    position: fixed;
    top: 0;
    width: 100%;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(10px);
    z-index: 1000;
    padding: 1rem 0;
    transition: all 0.3s ease;
}}

.nav-container {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.nav-logo {{
    font-size: 1.5rem;
    font-weight: bold;
    color: {primary};
}}

.nav-menu {{
    display: flex;
    list-style: none;
    gap: 2rem;
}}

.nav-menu a {{
    text-decoration: none;
    color: #333;
    font-weight: 500;
    transition: color 0.3s;
    position: relative;
}}

.nav-menu a:hover {{
    color: {primary};
}}

.nav-menu a::after {{
    content: '';
    position: absolute;
    bottom: -5px;
    left: 0;
    width: 0;
    height: 2px;
    background: {primary};
    transition: width 0.3s;
}}

.nav-menu a:hover::after {{
    width: 100%;
}}

/* Hero Section */
.hero {{
    background: linear-gradient(135deg, {primary} 0%, {secondary} 100%);
    color: white;
    padding: 120px 0 80px;
    display: flex;
    align-items: center;
    min-height: 100vh;
}}

.hero-content {{
    flex: 1;
    max-width: 600px;
    margin: 0 auto;
    text-align: center;
}}

.hero h1 {{
    font-size: 3.5rem;
    margin-bottom: 1rem;
    animation: fadeInUp 1s ease;
}}

.highlight {{
    color: #ffd700;
}}

.hero h2 {{
    font-size: 1.8rem;
    margin-bottom: 1rem;
    opacity: 0.9;
    animation: fadeInUp 1s ease 0.2s both;
}}

.hero p {{
    font-size: 1.2rem;
    margin-bottom: 2rem;
    opacity: 0.8;
    animation: fadeInUp 1s ease 0.4s both;
}}

.hero-buttons {{
    display: flex;
    gap: 1rem;
    justify-content: center;
    animation: fadeInUp 1s ease 0.6s both;
}}

.hero-image {{
    flex: 1;
    display: flex;
    justify-content: center;
    align-items: center;
}}

.profile-circle {{
    width: 300px;
    height: 300px;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.1);
    display: flex;
    align-items: center;
    justify-content: center;
    border: 3px solid rgba(255, 255, 255, 0.3);
    animation: float 3s ease-in-out infinite;
}}

.profile-circle i {{
    font-size: 8rem;
    opacity: 0.8;
}}

/* Buttons */
.btn {{
    padding: 12px 30px;
    border: none;
    border-radius: 50px;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    text-decoration: none;
    display: inline-block;
    transition: all 0.3s;
}}

.btn-primary {{
    background: white;
    color: {primary};
}}

.btn-primary:hover {{
    transform: translateY(-3px);
    box-shadow: 0 10px 25px rgba(255, 255, 255, 0.3);
}}

.btn-secondary {{
    background: transparent;
    color: white;
    border: 2px solid white;
}}

.btn-secondary:hover {{
    background: white;
    color: {primary};
}}

/* Sections */
.section-title {{
    text-align: center;
    font-size: 2.5rem;
    margin-bottom: 3rem;
    color: #2c3e50;
    position: relative;
}}

.section-title::after {{
    content: '';
    position: absolute;
    bottom: -10px;
    left: 50%;
    transform: translateX(-50%);
    width: 80px;
    height: 3px;
    background: {primary};
}}

/* About Section */
.about {{
    padding: 100px 0;
}}

.about-content {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4rem;
    align-items: center;
}}

.about-text p {{
    font-size: 1.1rem;
    margin-bottom: 1.5rem;
    color: #666;
    line-height: 1.8;
}}

.about-stats {{
    display: flex;
    gap: 2rem;
    margin-top: 2rem;
}}

.stat {{
    text-align: center;
}}

.stat h3 {{
    font-size: 2rem;
    color: {primary};
    margin-bottom: 0.5rem;
}}

.about-image {{
    display: flex;
    justify-content: center;
}}

.image-placeholder {{
    width: 300px;
    height: 300px;
    background: linear-gradient(135deg, {primary}, {secondary});
    border-radius: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 4rem;
}}

/* Skills Section */
.skills {{
    padding: 100px 0;
    background: #f8fafc;
}}

.skills-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
    gap: 3rem;
}}

.skill-category h3 {{
    font-size: 1.5rem;
    margin-bottom: 2rem;
    color: {primary};
}}

.skill-item {{
    margin-bottom: 2rem;
}}

.skill-item span {{
    display: block;
    margin-bottom: 0.5rem;
    font-weight: 600;
}}

.skill-bar {{
    height: 8px;
    background: #e2e8f0;
    border-radius: 4px;
    overflow: hidden;
}}

.skill-progress {{
    height: 100%;
    background: linear-gradient(135deg, {primary}, {secondary});
    border-radius: 4px;
    transition: width 1s ease;
}}

/* Projects Section */
.projects {{
    padding: 100px 0;
}}

.projects-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
    gap: 2rem;
}}

.project-card {{
    background: white;
    border-radius: 15px;
    overflow: hidden;
    box-shadow: 0 5px 25px rgba(0,0,0,0.1);
    transition: transform 0.3s;
}}

.project-card:hover {{
    transform: translateY(-10px);
}}

.project-image {{
    height: 200px;
    background: linear-gradient(135deg, {primary}, {secondary});
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
    font-size: 3rem;
}}

.project-content {{
    padding: 2rem;
}}

.project-content h3 {{
    margin-bottom: 1rem;
    color: #2c3e50;
}}

.project-content p {{
    color: #666;
    margin-bottom: 1.5rem;
}}

.project-tech {{
    display: flex;
    gap: 0.5rem;
    margin-bottom: 1.5rem;
    flex-wrap: wrap;
}}

.project-tech span {{
    background: {primary};
    color: white;
    padding: 0.3rem 0.8rem;
    border-radius: 15px;
    font-size: 0.8rem;
}}

.project-links {{
    display: flex;
    gap: 1rem;
}}

.project-link {{
    color: {primary};
    text-decoration: none;
    font-weight: 600;
    transition: color 0.3s;
}}

.project-link:hover {{
    color: {secondary};
}}

/* Contact Section */
.contact {{
    padding: 100px 0;
    background: #f8fafc;
}}

.contact-content {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 4rem;
}}

.contact-item {{
    display: flex;
    align-items: center;
    gap: 1rem;
    margin-bottom: 2rem;
}}

.contact-item i {{
    font-size: 1.5rem;
    color: {primary};
    width: 30px;
}}

.social-links {{
    display: flex;
    gap: 1rem;
    margin-top: 2rem;
}}

.social-links a {{
    width: 50px;
    height: 50px;
    background: {primary};
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    text-decoration: none;
    transition: all 0.3s;
}}

.social-links a:hover {{
    background: {secondary};
    transform: translateY(-3px);
}}

.contact-form {{
    background: white;
    padding: 2rem;
    border-radius: 15px;
    box-shadow: 0 5px 25px rgba(0,0,0,0.1);
}}

.form-row {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
}}

.form-group {{
    margin-bottom: 1.5rem;
}}

.form-group input,
.form-group textarea {{
    width: 100%;
    padding: 12px;
    border: 2px solid #e2e8f0;
    border-radius: 8px;
    font-size: 1rem;
    transition: border-color 0.3s;
}}

.form-group input:focus,
.form-group textarea:focus {{
    outline: none;
    border-color: {primary};
}}

.form-group textarea {{
    min-height: 120px;
    resize: vertical;
}}

/* Footer */
.footer {{
    background: #2c3e50;
    color: white;
    text-align: center;
    padding: 2rem 0;
}}

/* Animations */
@keyframes fadeInUp {{
    from {{
        opacity: 0;
        transform: translateY(30px);
    }}
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

@keyframes float {{
    0%, 100% {{
        transform: translateY(0);
    }}
    50% {{
        transform: translateY(-20px);
    }}
}}

/* Responsive */
@media (max-width: 768px) {{
    .hero {{
        flex-direction: column;
        text-align: center;
        padding: 100px 0 60px;
    }}
    
    .hero h1 {{
        font-size: 2.5rem;
    }}
    
    .about-content,
    .contact-content {{
        grid-template-columns: 1fr;
        gap: 2rem;
    }}
    
    .form-row {{
        grid-template-columns: 1fr;
    }}
    
    .hero-buttons {{
        flex-direction: column;
        align-items: center;
    }}
    
    .nav-menu {{
        display: none;
    }}
}}'''

    js = '''// Smooth scrolling navigation
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            const offsetTop = target.offsetTop - 80;
            window.scrollTo({
                top: offsetTop,
                behavior: 'smooth'
            });
        }
    });
});

// Navbar scroll effect
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.style.background = 'rgba(255, 255, 255, 0.98)';
        navbar.style.boxShadow = '0 2px 20px rgba(0, 0, 0, 0.1)';
    } else {
        navbar.style.background = 'rgba(255, 255, 255, 0.95)';
        navbar.style.boxShadow = 'none';
    }
});

// Skill bars animation
const skillBars = document.querySelectorAll('.skill-progress');
const skillsSection = document.querySelector('.skills');

const animateSkills = () => {
    skillBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0%';
        setTimeout(() => {
            bar.style.width = width;
        }, 500);
    });
};

// Intersection Observer for animations
const observerOptions = {
    threshold: 0.3,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            if (entry.target === skillsSection) {
                animateSkills();
            }
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe sections for animation
document.querySelectorAll('.about, .skills, .projects, .contact').forEach(section => {
    section.style.opacity = '0';
    section.style.transform = 'translateY(20px)';
    section.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
    observer.observe(section);
});

// Contact form handling
document.querySelector('.contact-form').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const formData = new FormData(this);
    const name = this.querySelector('input[type="text"]').value;
    const email = this.querySelector('input[type="email"]').value;
    const subject = this.querySelectorAll('input[type="text"]')[1].value;
    const message = this.querySelector('textarea').value;
    
    if (name && email && subject && message) {
        alert('Thank you for your message! I will get back to you soon.');
        this.reset();
    } else {
        alert('Please fill in all fields.');
    }
});

// Project cards hover effect
document.querySelectorAll('.project-card').forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-10px) scale(1.02)';
    });
    
    card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0) scale(1)';
    });
});

console.log('Portfolio website loaded successfully! 🚀');'''

    return {'html': html, 'css': css, 'js': js}

def generate_restaurant_code(input_text, company_name, color_scheme):
    """Generate a restaurant/cafe website"""
    # Implementation similar to other generators but for restaurants
    # This is a simplified version for brevity
    return generate_business_website(input_text, company_name, color_scheme)

def generate_app_code(input_text, text_lower):
    """Generate general application code"""
    # Implementation for general apps
    return generate_business_website(input_text, "Your App", {'primary': '#667eea', 'secondary': '#764ba2'})

def generate_business_website(input_text, company_name, color_scheme):
    """Generate a general business website (fallback)"""
    # This is the existing business website generator
    # ... (keeping the existing implementation)
    
    text_lower = input_text.lower()
    
    # Extract basic features
    has_navbar = any(word in text_lower for word in ['navigation', 'navbar', 'nav', 'menu', 'header'])
    has_hero = any(word in text_lower for word in ['hero', 'banner', 'landing', 'tagline', 'slogan'])
    has_contact_form = any(word in text_lower for word in ['contact form', 'contact', 'form', 'inquiry'])
    has_features = any(word in text_lower for word in ['features', 'services', 'benefits', 'offerings'])
    
    # Extract navigation items and tagline
    nav_items = extract_nav_items(input_text)
    tagline = extract_tagline(input_text)
    
    # Generate basic business website
    # ... (use existing business website generation logic)
    
    # This is a simplified version for brevity
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{company_name}</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <h2 class="nav-logo">{company_name}</h2>
            <ul class="nav-menu">
                {''.join(f'<li><a href="#{item.lower()}">{item}</a></li>' for item in nav_items)}
            </ul>
        </div>
    </nav>
    
    <section class="hero">
        <div class="hero-content">
            <h1>{tagline}</h1>
            <p>Welcome to {company_name}. We deliver exceptional results.</p>
            <button class="btn-primary">Get Started</button>
        </div>
    </section>
    
    <main class="content">
        <h2>About {company_name}</h2>
        <p>{input_text[:200]}...</p>
        
        {"<section class='features'><h2>Our Services</h2><div class='feature-grid'><div class='feature-card'><h3>Quality Service</h3><p>We provide top-notch quality.</p></div><div class='feature-card'><h3>Professional Team</h3><p>Our experienced team delivers results.</p></div><div class='feature-card'><h3>Customer Support</h3><p>24/7 support for your success.</p></div></div></section>" if has_features else ""}
        
        {"<section class='contact'><h2>Contact Us</h2><form class='contact-form'><input type='text' placeholder='Your Name' required><input type='email' placeholder='Your Email' required><textarea placeholder='Your Message' required></textarea><button type='submit'>Send Message</button></form></section>" if has_contact_form else ""}
    </main>
    
    <footer class="footer">
        <p>&copy; 2024 {company_name}. All rights reserved.</p>
    </footer>
    
    <script src="script.js"></script>
</body>
</html>'''

    primary_color = color_scheme.get('primary', '#3b82f6')
    
    css = f'''/* Basic styles */
* {{ margin: 0; padding: 0; box-sizing: border-box; }}

body {{
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    line-height: 1.6;
    color: #333;
}}

.navbar {{
    background: {primary_color};
    color: white;
    padding: 1rem 0;
    position: fixed;
    top: 0;
    width: 100%;
    z-index: 1000;
}}

.nav-container {{
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}}

.nav-menu {{
    display: flex;
    list-style: none;
    gap: 2rem;
}}

.nav-menu a {{
    color: white;
    text-decoration: none;
    transition: opacity 0.3s;
}}

.nav-menu a:hover {{ opacity: 0.8; }}

.hero {{
    background: linear-gradient(135deg, {primary_color}, #764ba2);
    color: white;
    padding: 150px 0 100px;
    text-align: center;
}}

.hero h1 {{ font-size: 3rem; margin-bottom: 1rem; }}
.hero p {{ font-size: 1.2rem; margin-bottom: 2rem; }}

.btn-primary {{
    background: white;
    color: {primary_color};
    padding: 12px 30px;
    border: none;
    border-radius: 5px;
    font-size: 1.1rem;
    cursor: pointer;
    transition: transform 0.3s;
}}

.btn-primary:hover {{ transform: translateY(-2px); }}

.content {{
    max-width: 1200px;
    margin: 80px auto 0;
    padding: 40px 20px;
}}

.features {{ margin: 60px 0; }}
.feature-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 2rem;
    margin-top: 2rem;
}}

.feature-card {{
    background: #f8f9fa;
    padding: 2rem;
    border-radius: 10px;
    text-align: center;
    transition: transform 0.3s;
}}

.feature-card:hover {{ transform: translateY(-5px); }}

.contact-form {{
    max-width: 600px;
    margin: 2rem auto;
    display: flex;
    flex-direction: column;
    gap: 1rem;
}}

.contact-form input,
.contact-form textarea {{
    padding: 12px;
    border: 2px solid #ddd;
    border-radius: 5px;
    font-size: 1rem;
}}

.contact-form button {{
    background: {primary_color};
    color: white;
    padding: 12px;
    border: none;
    border-radius: 5px;
    cursor: pointer;
    font-size: 1.1rem;
}}

.footer {{
    background: #333;
    color: white;
    text-align: center;
    padding: 2rem;
}}

@media (max-width: 768px) {{
    .hero h1 {{ font-size: 2rem; }}
    .nav-menu {{ flex-direction: column; gap: 1rem; }}
    .feature-grid {{ grid-template-columns: 1fr; }}
}}'''

    js = '''// Smooth scrolling and basic interactions
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});

// Form handling
const contactForm = document.querySelector('.contact-form');
if (contactForm) {
    contactForm.addEventListener('submit', function(e) {
        e.preventDefault();
        alert('Thank you for your message! We will get back to you soon.');
        this.reset();
    });
}

console.log('Website loaded successfully!');'''

    return {'html': html, 'css': css, 'js': js}

# Keep all the existing helper functions
def extract_company_name(text):
    patterns = [
        r'"([^"]*)"', r"'([^']*)'", r'called "([^"]*)"',
        r'called ([A-Z][A-Za-z\s&]+?)(?:\s|$|\.)',
        r'for ([A-Z][A-Za-z\s&]+?)(?:\s(?:with|website|page)|$)'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            name = match.group(1).strip()
            if len(name) > 2 and len(name) < 50:
                return name
    
    return "Your Company"

def extract_color_scheme(text):
    color_map = {
        'blue': {'primary': '#3b82f6', 'secondary': '#1e40af'},
        'red': {'primary': '#ef4444', 'secondary': '#dc2626'},
        'green': {'primary': '#10b981', 'secondary': '#059669'},
        'purple': {'primary': '#8b5cf6', 'secondary': '#7c3aed'},
        'orange': {'primary': '#f97316', 'secondary': '#ea580c'},
        'pink': {'primary': '#ec4899', 'secondary': '#db2777'},
        'dark': {'primary': '#1f2937', 'secondary': '#111827'},
    }
    
    text_lower = text.lower()
    for color, scheme in color_map.items():
        if color in text_lower:
            return scheme
    
    return color_map['blue']

def extract_nav_items(text):
    default_nav = ['Home', 'About', 'Services', 'Contact']
    nav_pattern = r'(?:navigation|nav|menu).*?(?:with|including)\s*([^.]+)'
    match = re.search(nav_pattern, text.lower())
    
    if match:
        nav_text = match.group(1)
        items = []
        for item in nav_text.split(','):
            item = item.strip().replace(' and ', ',').replace(' links', '')
            if item and len(item) < 20:
                items.append(item.title())
        if items:
            return items[:6]
    
    return default_nav

def extract_tagline(text):
    patterns = [
        r'tagline "([^"]*)"', r"tagline '([^']*)'",
        r'slogan "([^"]*)"', r'"([^"]*)".*tagline'
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1)
    
    return "Welcome to Our Company"

def extract_title_from_text(text):
    company_name = extract_company_name(text)
    text_lower = text.lower()
    
    if 'todo' in text_lower or 'task' in text_lower:
        return "Todo List App"
    elif 'calculator' in text_lower:
        return "Calculator App"
    elif 'weather' in text_lower:
        return "Weather App"
    elif 'portfolio' in text_lower:
        return f"{company_name} - Portfolio"
    elif 'restaurant' in text_lower or 'coffee' in text_lower:
        return f"{company_name} - Restaurant"
    else:
        return f"{company_name} - Website"

# Keep all the existing view functions
@api_view(['POST'])
@permission_classes([AllowAny])
def generate_code(request):
    global CODE_COUNTER
    
    input_text = request.data.get('input_text', '')
    
    if not input_text.strip():
        return Response({'error': 'Input text is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        generated_code = generate_code_from_text(input_text)
        title = extract_title_from_text(input_text)
        
        CODE_COUNTER += 1
        code_id = CODE_COUNTER
        
        code_data = {
            'id': code_id,
            'title': title,
            'input_text': input_text,
            'html_code': generated_code['html'],
            'css_code': generated_code['css'],
            'js_code': generated_code['js'],
            'created_at': time.time()
        }
        
        GENERATED_CODES[code_id] = code_data
        return Response(code_data, status=status.HTTP_201_CREATED)
    
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_recent_codes(request):
    recent_codes = list(GENERATED_CODES.values())[-10:]
    return Response(recent_codes)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_code_detail(request, code_id):
    try:
        code = GENERATED_CODES.get(int(code_id))
        if not code:
            return Response({'error': 'Code not found'}, status=status.HTTP_404_NOT_FOUND)
        return Response(code)
    except (ValueError, KeyError):
        return Response({'error': 'Invalid code ID'}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def run_code(request, code_id):
    try:
        code_instance = GENERATED_CODES.get(int(code_id))
        if not code_instance:
            return Response({'error': 'Code not found'}, status=status.HTTP_404_NOT_FOUND)
        
        execution_output = "Code executed successfully! Preview is ready."
        
        return Response({
            'execution_id': f"exec_{code_id}",
            'output': execution_output,
            'status': 'success'
        })
        
    except (ValueError, KeyError):
        return Response({'error': 'Invalid code ID'}, status=status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

@api_view(['GET'])
@permission_classes([AllowAny])
def preview_code(request, code_id):
    try:
        code_instance = GENERATED_CODES.get(int(code_id))
        if not code_instance:
            return Response({'error': 'Code not found'}, status=status.HTTP_404_NOT_FOUND)
        
        preview_html = code_instance['html_code'].replace(
            '<link rel="stylesheet" href="style.css">',
            f'<style>{code_instance["css_code"]}</style>'
        ).replace(
            '<script src="script.js"></script>',
            f'<script>{code_instance["js_code"]}</script>'
        )
        
        return Response({
            'html': preview_html,
            'title': code_instance['title']
        })
        
    except (ValueError, KeyError):
        return Response({'error': 'Invalid code ID'}, status=status.HTTP_400_BAD_REQUEST)
