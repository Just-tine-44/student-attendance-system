Webcam.set({
  width: 320,
  height: 240,
  flip_horiz: true,
  image_format: 'jpeg',
  jpeg_quality: 90,
  fps: 45,
});
Webcam.attach('#my_camera');

function take_snapshot() {
  Webcam.snap(function (data_uri) {
    let idno = document.getElementById('IDNO').value;
    let lastname = document.getElementById('LASTNAME').value;
    let firstname = document.getElementById('FIRSTNAME').value;
    let course = document.getElementById('COURSE').value;
    let level = document.getElementById('LEVEL').value;

    document.getElementById('results').innerHTML =
      '<img id="imageprev" src="' + data_uri + '"/>';

    document.getElementById('resultId').value = idno;
    document.getElementById('resultLastName').value = lastname;
    document.getElementById('resultFirstName').value = firstname;
    document.getElementById('resultCourse').value = course;
    document.getElementById('resultLevel').value = level;

    document.getElementById('IDNO').value = '';
    document.getElementById('LASTNAME').value = '';
    document.getElementById('FIRSTNAME').value = '';
    document.getElementById('COURSE').value = '';
    document.getElementById('LEVEL').value = '';
  });
}

function save_snapshot() {
    // Get form values from the results section
    var idno = document.getElementById('resultId').value;
    var lastname = document.getElementById('resultLastName').value;
    var firstname = document.getElementById('resultFirstName').value;
    var course = document.getElementById('resultCourse').value;
    var level = document.getElementById('resultLevel').value;
    
    // Get the image data from the results div
    var image = document.getElementById('results').getElementsByTagName('img')[0];
    
    // Create a form data object
    var formData = new FormData();
    formData.append('IDNO', idno);
    formData.append('LASTNAME', lastname);
    formData.append('FIRSTNAME', firstname);
    formData.append('COURSE', course);
    formData.append('LEVEL', level);
    
    // Add image data to form
    if (image && image.src) {
        formData.append('image', image.src);
    }
    
    // Submit form via fetch
    fetch('/addstudent', {
        method: 'POST',
        body: formData
    })
    .then(response => {
        if (response.ok) {
            // Redirect to students list
            window.location.href = "/studentslist";
        } else {
            // Handle error
            console.error('Response not OK');
            alert('Failed to save student');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('An error occurred while saving student');
    });
}