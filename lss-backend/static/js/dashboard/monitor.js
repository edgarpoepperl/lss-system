export function monitorLog(message){

    const box = document.getElementById("monitorLog");

    if(!box) return;

    const time = new Date().toLocaleTimeString();

    const row = document.createElement("div");

    row.innerText = `${time}  ${message}`;

    box.prepend(row);

}
