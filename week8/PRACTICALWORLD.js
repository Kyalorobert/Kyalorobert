// JAVASCRIPT
const name = "Brian";
const age = 28;
console.log(`Name: ${name}, Age: ${age}`);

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


const analyzeDay = (sleep, water, steps) => {
    const hitGoal = steps >= 10000;
    let rating;
    if (sleep >= 7.5 && water >= 8 && hitGoal) {
        rating = "Excellent";
    } else if (hitGoal) {
        rating = "Good";
    } else if (sleep>= 7.0) {
        rating = "Averange";
    } else{
        rating = "Below target";
    }
    return{ sleep, water, steps, hitGoal, rating};
}