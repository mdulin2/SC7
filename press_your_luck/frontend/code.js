// https://stackoverflow.com/questions/55975895/stream-audio-over-websocket-with-low-latency-and-no-interruption


// Constants --
var host = "localhost"
var http_port = "80"; 
var wss_port = "80"; 
var http_host = "http://" + host + ":" + http_port + "/api"; 
var wss_host = "ws://" + host + ":" + wss_port + "/websocket";


// Globals for the timed intervals. Required to cancel the operations
var higherLevelIntervalId = -1; 
var lowerLevelIntervalId = -1; 
var socketInitialized = false; 

// Websocket communication kept with the server for processing
var socket;  

// Call this function to setup the websockets
var oscillator1; 
var oscillator2; 
var audioPlayer = false; 
var gameId;

var number_tones = [[697, 770, 852, 941], [1209, 1336, 1477, 1633]]
var entry_list = ["1", "2", "3", "A", "4", "5", "6", "B", "7", "8", "9", "C", "*", "0", "#", "D"]

other_dtmf = {
    "COIN" : [1700, 2200],
    "DIAL": [350, 440]
}

async function initializeGame(){
    const response = await fetch(http_host + "/startPlay"); 

    var jsonData = await response.json();
    gameId = jsonData['gameId']; 

    // Create the websocket with a particular caller id. Global variable :)
    socket = new WebSocket(wss_host + "/" + gameId);

    // Websocket is ready to go!
    socket.addEventListener("open",
        function(event){
            socketInitialized = true; 
            socket.send(JSON.stringify({"action" : "start"}));
        }
    ); 

    // Receive incoming messages on websocket
    socket.onmessage = function(e){
        receiveMessageWebSocket(e); 
    }
}

// The bulky function that handles the websocket handling functionality
function receiveMessageWebSocket(event){
    var responseJson = JSON.parse(event.data);

    receiveMessage(responseJson);
}

async function press_button(){
    if(!socketInitialized){
        console.log("Socket not going...");
        return; 
    }

    //socket.send(JSON.stringify({"action" : "press"}));
    const response = await fetch(http_host + "/press/" + gameId); 
}

// Start or stop the audio processing
async function listenToGame(){

    // Already listening
    if(higherLevelIntervalId != -1 || socketInitialized == true){
        return; 
    }
    await initializeGame();
}

async function receiveMessage(responseJsonAll){
    renderMap(responseJsonAll['screen'], responseJsonAll['box'], responseJsonAll['state'] != null);

    // Nothing more to do atm.
    if(responseJsonAll['state'] === null){
        return; 
    }

    // Set the flag information for the user once they have won enough money!
    if(responseJsonAll['flag'] != undefined){
        var flagDiv = document.getElementById("flagData");
        var flagText = document.getElementById("flagText");
        flagText.innerText = responseJsonAll['flag'];
        flagDiv.style.display = "block";
    }

    // Flashing effect on the selector image
    // State updates should have stopped at this point...
    if(responseJsonAll['state'] === 'reroll'){
        // Big shot! :) 
        // Graphic for 'REROLL'

        // Set a timer to update to 'continue' for more updates :) 
        var resultDiv = document.getElementById("rewardResult"); 
        resultDiv.innerText = "Money and another spin. Go again!";
        setTimeout(function() {
            socket.send(JSON.stringify({"action" : "continue"}));
        }, 3000); // Two seconds of glory! :)

    } else{

        var resultDiv = document.getElementById("rewardResult"); 
        if(responseJsonAll['state'] == "amount"){
            resultDiv.innerText = "You won money! By no reroll... try again";
        }
        else if(responseJsonAll['state'] == "vacation"){
            resultDiv.innerText = "You won a vacation to " + responseJsonAll['location'] + "! By no reroll...";
        }
        else if(responseJsonAll['state'] == "whammy"){
            resultDiv.innerText = "You lost it all... whammy! Try again?";
        }

        // Reinitialize to allow for a replay on the same page.
        socket.close();
        socketInitialized = false;
        setTimeout(function() {
            resultDiv.innerText = "Press 'Play' to try again :)"
        }, 8000);
    }

    const response = await fetch(http_host + "/score/" + gameId);
    var jsonData = await response.json();
    var moneyDiv = document.getElementById("moneyData");
    moneyDiv.innerText = "$" + jsonData['score'].toString();
    return; 
}

async function renderMap(data, spot, is_complete){
    console.log("Map data:", data);
    for(var index=0; index < data.length; index+=1){
        item_data = data[index];
        if(item_data[0] == 0){
            url = "/images/whammy.png"
        }
        else if(item_data[0] == 1){
            url = "/images/reroll_" + item_data[1].toString() + ".png" // TODO - get a better image for this
        }
        else if(item_data[0] == 3){
            url = "/images/" + item_data[1] + ".png"
        }
        else if(item_data[0] == 2){
                url = "/images/" + "vacation" + ".png"
        }else{
            console.log("miss...");
        }

        var tile = document.getElementById("tile_"+(index).toString());

        // Remove all tile classes and force animation to stop immediately
        tile.classList.remove("tile-active", "tile-selected");

        // Force animation to stop by setting it to none, then triggering a reflow
        if(spot != index) {
            tile.style.animation = "none";
            // Force reflow to ensure animation stops
            void tile.offsetWidth;
        }

        tile.innerHTML = "<img src='" + url + "'/>";

        if(spot == index && is_complete){
            // Final selected tile with blinking glow
            tile.style.animation = "";  // Clear inline animation style
            tile.classList.add("tile-selected");
        }
        else if(spot == index){
            // Active tile with pulsing glow
            tile.style.animation = "";  // Clear inline animation style
            tile.classList.add("tile-active");
        }
    }
}

// https://stackoverflow.com/questions/58785295/use-javascript-to-record-audio-as-wav-in-chrome
// https://webaudiodemos.appspot.com/AudioRecorder/index.html
