//DOM Manipulation and Events

// This page has a hidden element with id "d1target"
// Let's select it, read it, then change it

const el = document.querySelector('#d1target');

console.log("Tag name:", el.tagName);
console.log("Text content:", el.textContent);
console.log("Class list:", [...el.classList].join(', '));

// Change its content
el.textContent = "Updated by JavaScript";
console.log("New content:", el.textContent);

// Select all elements with class "d1item"
const items = document.querySelectorAll('.d1item');
console.log("\nNumber of .d1item elements:", items.length);

// Loop and read each one
items.forEach((item, index) => {
  console.log(`Item ${index}: ${item.textContent}`);
});

//Changing Content and Style//
// Get the live display panel for this exercise
const panel = document.querySelector('#d2panel');

// Change text content
panel.textContent = "SMP Daily Report";
console.log("Set text:", panel.textContent);

// Change style properties
panel.style.color = "#4ecca3";
panel.style.fontWeight = "bold";
panel.style.padding = "8px";
panel.style.background = "#0a1628";
panel.style.borderRadius = "4px";
console.log("Styles applied");

// innerHTML adds HTML structure
panel.innerHTML = `
  <strong style="color:#f5a623;">Day 37</strong>
  | Steps: <span style="color:#4ecca3;">11,240</span>
  | Sleep: <span style="color:#a5d6ff;">7.5h</span>
  | Rating: <span style="color:#e94560;">Excellent</span>
`;
console.log("HTML injected into panel");

// Create a brand new element and append it
const newItem = document.createElement('p');
newItem.textContent = "Created by JavaScript at runtime";
newItem.style.color = "#8b949e";
newItem.style.fontSize = "0.85rem";
newItem.style.marginTop = "4px";
panel.appendChild(newItem);
console.log("New element appended");

//Events//
// Wire up the buttons in the live demo below
const addBtn    = document.querySelector('#d3addBtn');
const clearBtn  = document.querySelector('#d3clearBtn');
const logInput  = document.querySelector('#d3input');
const logList   = document.querySelector('#d3list');
const countEl   = document.querySelector('#d3count');

let count = 0;

addBtn.addEventListener('click', () => {
  const value = logInput.value.trim();
  if (!value) {
    console.log("No input to add.");
    return;
  }

  // Create new list item
  const li = document.createElement('li');
  li.textContent = value;
  li.style.padding = "4px 0";
  li.style.borderBottom = "1px solid #30363d";
  logList.appendChild(li);

  count++;
  countEl.textContent = `Entries: ${count}`;
  logInput.value = "";
  logInput.focus();
  console.log(`Added: "${value}"`);
});

clearBtn.addEventListener('click', () => {
  logList.innerHTML = "";
  count = 0;
  countEl.textContent = "Entries: 0";
  console.log("Log cleared.");
});

//Reading Form Inputs//
// Wire up the SMP check-in form below
const form      = document.querySelector('#d4form');
const resultEl  = document.querySelector('#d4result');

form.addEventListener('submit', (event) => {
  event.preventDefault(); // Stop page reload

  // Read field values
  const name  = document.querySelector('#d4name').value.trim();
  const sleep = parseFloat(document.querySelector('#d4sleep').value);
  const water = parseInt(document.querySelector('#d4water').value);
  const steps = parseInt(document.querySelector('#d4steps').value);

  // Validate
  if (!name || isNaN(sleep) || isNaN(water) || isNaN(steps)) {
    resultEl.style.color = "#ff7b72";
    resultEl.textContent = "All fields are required.";
    return;
  }

  // Assess
  const hitGoal = steps >= 10000;
  const rating  = sleep >= 7.5 && water >= 8 && hitGoal ? "Excellent"
                : hitGoal                               ? "Good"
                : sleep >= 7.0                          ? "Average"
                : "Below target";

  // Display result
  resultEl.style.color = hitGoal ? "#4ecca3" : "#f5a623";
  resultEl.innerHTML = `
    <strong>${name}</strong>
    | Sleep: ${sleep}h | Water: ${water}gl | Steps: ${steps.toLocaleString()}
    | Goal: <strong>${hitGoal ? "HIT" : "MISS"}</strong>
    | Rating: <strong>${rating}</strong>
  `;

  console.log(`Check-in: ${name} | ${rating} | Goal: ${hitGoal ? "HIT" : "MISS"}`);
});

console.log("Form listener attached. Fill and submit the form below.");

//Same Pattern, Different Context: Jua Kali Order Board//
// Simulates what the DOM event listener would log when a craftsman submits an order
const processOrder = (clientName, jobType, quoteKes) => {
  const isLargeJob = quoteKes >= 10000;
  const priority   = isLargeJob ? "High" : "Normal";
  return `Client: ${clientName} | Job: ${jobType} | Quote: KES ${quoteKes.toLocaleString()} | Priority: ${priority}`;
};

// Three orders submitted via the form
const orders = [
  ["Wanjiku Homes",    "Sliding gate",  32000],
  ["Mwangi Hardware", "Window grills",  7200],
  ["Ochieng Shop",    "Security door", 18500],
];

console.log("Order board:");
for (const [client, job, quote] of orders) {
  console.log("  " + processOrder(client, job, quote));
}

const totalQuoted = orders.reduce((sum, o) => sum + o[2], 0);
console.log(`\nTotal quoted today: KES ${totalQuoted.toLocaleString()}`);
