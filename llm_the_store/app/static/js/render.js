var scale = 2.5;
var INF = 100000000;

var camera, scene, renderer, controls, animationId;

var mouseX = 0, mouseY = 0;


function getContainerSize() {
    const width = document.getElementById('container').clientWidth;
    const height = document.getElementById('container').clientHeight || 800;
    return { width, height };
}


function initScene() {
    var container = $("#container")[0];

    const { width, height } = getContainerSize();
    camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 1000);
    camera.position.x = 0;
    camera.position.y = 0;
    camera.position.z = -zOffset;

    // scene

    scene = new THREE.Scene();

    var ambientLight = new THREE.AmbientLight(0xcccccc, 0.3);
    scene.add(ambientLight);

    var pointLight = new THREE.PointLight(0xeeeeee, 0.6);
    camera.add(pointLight);
    scene.add(camera);

    renderer = new THREE.WebGLRenderer();
    renderer.setPixelRatio(window.devicePixelRatio);
    renderer.setSize(width, height);
    renderer.domElement.id = "scene";
    container.appendChild(renderer.domElement);

    // document.addEventListener('mousemove', onDocumentMouseMove, false);
    window.addEventListener('resize', onWindowResize, false);

    controls = new THREE.TrackballControls(camera, renderer.domElement);
    controls.dynamicDampingFactor = 0.5;
    controls.rotateSpeed = 2;
    controls.zoomSpeed = 2;
    controls.panSpeed = 3;
}

function clearScene() {
    $("#scene").remove();
    cancelAnimationFrame(animationId);
}

function showOBJ(data) {
    var vertexCnt = 0, faceCnt = 0;
    var xMin = INF, yMin = INF, zMin = INF;
    var xMax = -INF, yMax = -INF, zMax = -INF;

    var dataLines = data.split('\n');
    for (var i = 0; i < dataLines.length; i++) {
        if (dataLines[i][0] == 'v' && dataLines[i][1] == ' ') {
            vertexCnt++;
            var vertexData = dataLines[i].split(' ');
            xMin = Math.min(xMin, vertexData[1]);
            xMax = Math.max(xMax, vertexData[1]);
            yMin = Math.min(yMin, vertexData[2]);
            yMax = Math.max(yMax, vertexData[2]);
            zMin = Math.min(zMin, vertexData[3]);
            zMax = Math.max(zMax, vertexData[3]);

        } else if (dataLines[i][0] == 'f' && dataLines[i][1] == ' ') {
            faceCnt++;
        } else {
            continue;
        }
    }

    xCenter = (xMin + xMax) / 2;
    yCenter = (yMin + yMax) / 2;
    zCenter = (zMin + zMax) / 2;
    zOffset = (zMax - zMin) * scale;
    console.log(xCenter, yCenter, zCenter, zOffset);

    initScene();

    var loader = new THREE.OBJLoader();
    mesh = loader.parse(data).children[0];
    mesh.geometry.translate(-xCenter, -yCenter, -zCenter);
    mesh.geometry.rotateZ(Math.PI);
    mesh.material.side = THREE.DoubleSide;
    scene.add(mesh);

    animate();
}

function loadObject(id) {
    clearScene();

    fetch(`/static/img/products/${id}.obj`)
        .then(res => res.text())
        .then(text => showOBJ(text));
}


function onWindowResize() {
    const { width, height } = getContainerSize();

    windowHalfX = width / 2;
    windowHalfY = height / 2;

    camera.aspect = width / height;
    camera.updateProjectionMatrix();

    renderer.setSize(width, height);

    controls.handleResize();
}


function animate() {
    animationId = requestAnimationFrame(animate);
    
    controls.update();
    renderer.render(scene, camera);

}


