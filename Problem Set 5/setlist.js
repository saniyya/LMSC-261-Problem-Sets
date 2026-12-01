
function setlist() {
    const artistName = "Laufey";
    const songNames = ["Madwoman","Lover Girl", "Silver Lining"];
    const songDurations = [239,164,198];
    let counter = 0;
    let totalDuration = 0;

    console.log(`Artist: ${artistName}`);
    for (const name of songNames) {
        console.log(`Song: ${name} | Duration: ${songDurations[counter]} seconds`);
        totalDuration = totalDuration + songDurations[counter]
        counter++;
    }

    console.log(`Total Duration: ${totalDuration} seconds`);
};

setlist();