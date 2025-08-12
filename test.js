const number = process.argv.length > 2 ? parseInt(process.argv[2]) : 5000;

function computePrime1(count) {
    for (let i = 2; i <= count; i++) {
        let nonReminderCount = 2;
        for (let j = 3; j < i; j++) {
            if (i % j == 0) {
                nonReminderCount++;
                break;
            }
        }
        if (nonReminderCount == 2) { }
    }
}
function computePrime2(count) {
    for (let i = 3; i <= count; i+=2) {
        let nonReminderCount = 2;
        for (let j = 3; j < i; j+=2) {
            if (i % j == 0) {
                nonReminderCount++;
                break;
            }
        }
        if (nonReminderCount == 2) { }
    }
}
let start = Date.now();
computePrime1(number);
let t1 = Date.now() - start;

start = Date.now();
computePrime2(number);
let t2 = Date.now() - start;

console.log(`computePrime1=${t1}, computePrime2=${t2}`);