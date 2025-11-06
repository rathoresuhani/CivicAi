let locationDetected = false;
let responseData = null;
let uploadedImage = null;
const detectLocationBtn = document.getElementById("detectLocationBtn");
const submitBtn = document.getElementById("submitBtn");
const reportForm = document.getElementById("reportForm");
const alertContainer = document.getElementById("alertContainer");
const loadingSection = document.getElementById("loadingSection");
const resultSection = document.getElementById("resultSection");
const sendAuthorityBtn = document.getElementById("sendAuthorityBtn");

function showAlert(message, type) {
  const alertDiv = document.createElement("div");
  alertDiv.className = `alert alert-${type}`;
  alertDiv.textContent = message;
  alertContainer.innerHTML = "";
  alertContainer.appendChild(alertDiv);
  setTimeout(() => alertDiv.remove(), 5000);
}

imageUpload.addEventListener("change", function (e) {
  if (e.target.files.length > 0) {
    uploadedImage = e.target.files[0];
    if (locationDetected) {
      submitBtn.disabled = false;
    }
  }
});

detectLocationBtn.addEventListener("click", function () {
  if (!navigator.geolocation) {
    showAlert("Geolocation is not supported by your browser.", "error");
    return;
  }

  detectLocationBtn.disabled = true;
  detectLocationBtn.textContent = "Detecting...";

  navigator.geolocation.getCurrentPosition(
    function (position) {
      document.getElementById("latitude").value = position.coords.latitude;
      document.getElementById("longitude").value = position.coords.longitude;
      document.getElementById(
        "submittedByText"
      ).innerText = `${name} (${contact})`;

      locationDetected = true;
      detectLocationBtn.textContent = "Location Detected ✓";
      detectLocationBtn.style.background = "#38a169";
      showAlert("Location detected successfully!", "success");

      if (uploadedImage) submitBtn.disabled = false;
    },
    function (error) {
      detectLocationBtn.disabled = false;
      detectLocationBtn.textContent = "Detect Location";
      let errorMsg = "Unable to retrieve location. ";

      switch (error.code) {
        case error.PERMISSION_DENIED:
          errorMsg += "Please allow location access.";
          break;
        case error.POSITION_UNAVAILABLE:
          errorMsg += "Location information unavailable.";
          break;
        case error.TIMEOUT:
          errorMsg += "Location request timed out.";
          break;
        default:
          errorMsg += "An unknown error occurred.";
      }
      showAlert(errorMsg, "error");
    }
  );
});

reportForm.addEventListener("submit", async function (e) {
  e.preventDefault();

  if (!uploadedImage || !locationDetected) {
    showAlert("Upload an image and detect location first.", "error");
    return;
  }

  const formData = new FormData();
  formData.append("name", document.getElementById("name").value);
  formData.append("contact", document.getElementById("contact").value);
  formData.append("description", description.value);
  formData.append("latitude", document.getElementById("latitude").value);
  formData.append("longitude", document.getElementById("longitude").value);
  formData.append("file", document.getElementById("imageUpload").files[0]);
  const imageUpload = document.getElementById("imageUpload");

  submitBtn.disabled = true;
  loadingSection.classList.remove("hidden");
  resultSection.classList.add("hidden");
  alertContainer.innerHTML = "";

  try {
    const response = await fetch("http://localhost:8000/report", {
      method: "POST",
      body: formData,
    });

    if (!response.ok) throw new Error("Server error while submitting.");

    responseData = await response.json();

    const reader = new FileReader();
    reader.onload = function (e) {
      document.getElementById(
        "imagePreview"
      ).innerHTML = `<img src="${e.target.result}" alt="Uploaded Issue">`;
    };
    reader.readAsDataURL(uploadedImage);

    document.getElementById("addressText").textContent =
      responseData.address || "Not available";
    document.getElementById("issueText").textContent =
      responseData.issue || "Not detected";
    document.getElementById("complaintText").textContent =
      responseData.complaint || "Not generated";

    loadingSection.classList.add("hidden");
    resultSection.classList.remove("hidden");
    showAlert("Report submitted successfully!", "success");
  } catch (error) {
    loadingSection.classList.add("hidden");
    showAlert("Error: " + error.message, "error");
    submitBtn.disabled = false;
  }
});

sendAuthorityBtn.addEventListener("click", async function () {
  if (!responseData) {
    showAlert("No report data available.", "error");
    return;
  }

  sendAuthorityBtn.disabled = true;
  sendAuthorityBtn.textContent = "Sending...";

  try {
    const response = await fetch("http://localhost:8000/send-email", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        complaint: responseData.complaint,
        issue: responseData.issue,
        address: responseData.address,
        authority_email: "authority@civic.gov.in",
      }),
    });

    if (!response.ok) throw new Error("Failed to send email.");

    showAlert("Complaint sent to authority successfully!", "success");
    sendAuthorityBtn.textContent = "Sent ✓";
    sendAuthorityBtn.style.background = "#38a169";
  } catch (error) {
    showAlert("Error sending to authority: " + error.message, "error");
    sendAuthorityBtn.disabled = false;
    sendAuthorityBtn.textContent = "Send to Authority";
  }
});
