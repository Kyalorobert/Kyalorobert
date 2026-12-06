// JAVASCRIPT
const n = "Brian";
const age = 28;
console.log(`Name: ${n}, Age: ${age}`);

// const for fixed values
const athleteName = "Brian Otieno";
const protocol = "SMP Phase I";
const targetSteps = 10000;

// let for values that change
let dayNumber = 1;
let stepCount = 0;

console.log("Athlete:", athleteName);
console.log("Protocol:", protocol);
console.log("Target steps:", targetSteps);

// Reassign let variable
dayNumber = 7;
stepCount = 11240;

console.log("\nDay:", dayNumber);
console.log("Steps logged:", stepCount);
console.log("Hit goal:", stepCount >= targetSteps);

// typeof checks the data type
console.log("\nTypes:");
console.log("athleteName:", typeof athleteName);   // string
console.log("targetSteps:", typeof targetSteps);   // number
console.log("hit goal:",    typeof true);           // boolean

//Strings and Template Literals
const nm = "Kamau";
const sleep = 7.5;
const steps = 12340;
const goal = 10000;

// Template literal: backticks + ${}
const report = `Athlete: ${nm}
Sleep:   ${sleep} hours
Steps:   ${steps.toLocaleString()}
Goal:    ${goal.toLocaleString()}
Result:  ${steps >= goal ? "HIT" : "MISS"}`;

console.log(report);

// String methods
const cty = "  nairobi  ";
console.log("\nRaw city:", `"${cty}"`);
console.log("Trimmed:", `"${cty.trim()}"`);
console.log("Upper:", cty.trim().toUpperCase());
console.log("Length:", cty.trim().length);

// String includes and startsWith
const skill = "phone repair";
console.log("\nIncludes 'repair':", skill.includes("repair"));
console.log("Starts with 'phone':", skill.startsWith("phone"));
console.log("Replace:", skill.replace("phone", "laptop"));

//ARRAY
// SMP skills list
const skills = ["welding", "tiling", "copywriting", "phone repair", "beekeeping"];

console.log("Skills:", skills);
console.log("First:", skills[0]);
console.log("Last:", skills[skills.length - 1]);
console.log("Count:", skills.length);

// Add and remove items
skills.push("plumbing");          // add to end
const removed = skills.shift();  // remove from front
console.log("\nAfter push + shift:", skills);
console.log("Removed:", removed);

// Array methods that return new arrays
const stepLog = [8200, 11400, 6300, 10050, 9800, 12100, 7500];

const hitDays = stepLog.filter(s => s >= 10000);
const doubled = stepLog.map(s => s * 2);
const total   = stepLog.reduce((sum, s) => sum + s, 0);
const average = total / stepLog.length;

console.log("\nStep log:", stepLog);
console.log("Hit days (>=10k):", hitDays);
console.log("Total steps:", total.toLocaleString());
console.log("Average:", Math.round(average).toLocaleString());

// Check membership
console.log("\nIncludes 6300:", stepLog.includes(6300));
console.log("Index of 9800:", stepLog.indexOf(9800));

//OBJECTS
// SMP member object
const member = {
  name: "Wanjiku Muthoni",
  city: "Nairobi",
  protocol: "SMP Phase II",
  weeksCompleted: 4,
  skills: ["copywriting", "social media"],
  stats: {
    avgSleep: 7.2,
    avgSteps: 9800,
    goalHitRate: 0.71
  }
};

// Access with dot notation
console.log("Name:", member.name);
console.log("City:", member.city);
console.log("Weeks done:", member.weeksCompleted);

// Access nested object
console.log("Avg sleep:", member.stats.avgSleep);
console.log("Goal hit rate:", `${(member.stats.goalHitRate * 100).toFixed(0)}%`);

// Access array inside object
console.log("Skills:", member.skills.join(", "));

// Add a new key
member.lastActive = "2026-07-14";
console.log("\nLast active:", member.lastActive);

// Destructure to pull out named keys
const {name, city, weeksCompleted} = member;
console.log(`\n${name} | ${city} | Week ${weeksCompleted}`);

// Object.keys and Object.entries
console.log("\nTop-level keys:", Object.keys(member));

//FUNCTIONS
// Arrow function with default parameter
const assessDay = (steps, goal = 10000) => {
  if (steps >= goal) return "HIT";
  return "MISS";
};

// Function returning an object
const analyzeDay = (sleep, water, steps) => {
  const hitGoal = steps >= 10000;
  let rating;
  if (sleep >= 7.5 && water >= 8 && hitGoal) {
    rating = "Excellent";
  } else if (hitGoal) {
    rating = "Good";
  } else if (sleep >= 7.0) {
    rating = "Average";
  } else {
    rating = "Below target";
  }
  return { sleep, water, steps, hitGoal, rating };
};

// Test with SMP data
const days = [
  [8.0, 10, 12100],
  [5.5,  4,  7800],
  [7.2,  8, 10050],
  [6.0,  5,  9200],
];

days.forEach(([sleep, water, steps]) => {
  const result = analyzeDay(sleep, water, steps);
  console.log(`Sleep:${result.sleep}h  Water:${result.water}gl  Steps:${result.steps.toLocaleString()}  --> ${result.rating}`);
});

//Same Patterns, Different Context: Jua Kali Workshop
const workshop = {
  name: "Kamau Metalworks",
  town: "Gikomba, Nairobi",
  craftsman: "Joseph Kamau"
};

const jobs = [
  { type: "Sliding gate",  materials_kes: 18000, labour_kes: 8000, paid: true  },
  { type: "Window grills", materials_kes:  6500, labour_kes: 4500, paid: true  },
  { type: "Door frame",    materials_kes:  4200, labour_kes: 2800, paid: false },
  { type: "Roof sheet",    materials_kes:  9800, labour_kes: 3200, paid: true  },
  { type: "Security door", materials_kes: 12000, labour_kes: 7000, paid: false },
];

const totalRevenue = jobs
  .filter(j => j.paid)
  .reduce((sum, j) => sum + j.materials_kes + j.labour_kes, 0);

const unpaidCount = jobs.filter(j => !j.paid).length;

console.log(`Workshop: ${workshop.name} | ${workshop.town}`);
console.log(`Craftsman: ${workshop.craftsman}`);
console.log(`Jobs completed: ${jobs.length}`);
console.log(`Revenue collected: KES ${totalRevenue.toLocaleString()}`);
console.log(`Unpaid jobs: ${unpaidCount}`);
console.log("\nJob breakdown:");
for (const job of jobs) {
  const total = job.materials_kes + job.labour_kes;
  const status = job.paid ? "PAID" : "UNPAID";
  console.log(`  ${job.type} | KES ${total.toLocaleString()} | ${status}`);
}
