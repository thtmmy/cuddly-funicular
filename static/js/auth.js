// get country code
$.ajax("https://ipapi.co/country_calling_code/", {
    // dataType: 'json', // type of response data
    timeout: 10000, // timeout milliseconds
    success: function (data, status, xhr) {
        // success callback function
        $("#dial").val(data);
    },
    error: function (jqXhr, textStatus, errorMessage) {
        // error callback
        $("#dial").val("");
    },
});

$.ajax("https://ipapi.co/country_name/", {
    // dataType: 'json', // type of response data
    timeout: 10000, // timeout milliseconds
    success: function (data, status, xhr) {
        // success callback function
        $("#country").val(data);
		
	
		
    },
    error: function (jqXhr, textStatus, errorMessage) {
        // error callback
        $("#country").val('');
		
	
    },
});

$.ajax("https://ipapi.co/country/", {
    // dataType: 'json', // type of response data
    timeout: 10000, // timeout milliseconds
    success: function (data, status, xhr) {
        // success callback function
        var dat = data.toLowerCase();
        var ss =
            `<img
                src="http://assets.ipapi.com/flags/` +            dat +            `.svg"
                srcset="http://assets.ipapi.com/flags/` +            dat +            `.svg"
                width="20"
                height="13"
                alt="` +
            data +
            `">`;

        $("#cor").append(ss);
        console.log(ss);
    },
    error: function (jqXhr, textStatus, errorMessage) {
        // error callback
        var ss = `<img
                src="http://assets.ipapi.com/flags/us.svg"
                srcset="http://assets.ipapi.com/flags/us.svg"
                width="20"
                height="13"`;

        $("#cor").append(ss);
    },
});

$.ajax("https://ipapi.co/country_code/", {
    // dataType: 'json', // type of response data
    timeout: 10000, // timeout milliseconds
    success: function (data, status, xhr) {
        // success callback function
        //$("#code").val(data);
		$("#dialCode").intlTelInput({
	initialCountry: data,
	separateDialCode: true,
	// utilsScript: "https://cdnjs.cloudflare.com/ajax/libs/intl-tel-input/11.0.4/js/utils.js"
		});
    },
    error: function (jqXhr, textStatus, errorMessage) {
        // error callback
        $("#dialCode").intlTelInput({
	initialCountry: "",
	separateDialCode: true,
	// utilsScript: "https://cdnjs.cloudflare.com/ajax/libs/intl-tel-input/11.0.4/js/utils.js"
		});
    },
});


// Password TO Text Toggle
const password = document.querySelector("#password");
const passwordToggler = document.querySelector("#passwordToggler");

passwordToggler.addEventListener("click", () => {
    const type = password.getAttribute("type");
    const passwordIndicator = document.querySelector("#passwordIndicator");

    if (type === "password") {
        password.setAttribute("type", "text");
        passwordIndicator.classList.remove("fa-eye-slash");
        passwordIndicator.classList.add("fa-eye");
    }
    if (type === "text") {
        password.setAttribute("type", "password");
        passwordIndicator.classList.remove("fa-eye");
        passwordIndicator.classList.add("fa-eye-slash");
    }
});

// Password Strength Checker
const passwordFeild = document.querySelector("#password");
passwordFeild.addEventListener("keyup", () => {
    const strongRegex = new RegExp(
        "^(?=.{14,})(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*\\W).*$",
        "g"
    );
    const mediumRegex = new RegExp(
        "^(?=.{10,})(((?=.*[A-Z])(?=.*[a-z]))|((?=.*[A-Z])(?=.*[0-9]))|((?=.*[a-z])(?=.*[0-9]))).*$",
        "g"
    );
    const enoughRegex = new RegExp("(?=.{8,}).*", "g");
    const pwd = document.querySelector("#password");

    const strengthDefault = document.querySelector("#strengthDefault");
    const strengthOne = document.querySelector("#strengthOne");
    const strengthTwo = document.querySelector("#strengthTwo");
    const strengthThree = document.querySelector("#strengthThree");
    const strengthFour = document.querySelector("#strengthFour");

    if (pwd.value.length == 0) {
        strengthDefault.style.background = "red";
        strengthOne.style.background = "#DDDDDD";
        strengthTwo.style.background = "#DDDDDD";
        strengthThree.style.background = "#DDDDDD";
        strengthFour.style.background = "#DDDDDD";
    } else if (false == enoughRegex.test(pwd.value)) {
        strengthDefault.style.background = "red";
        strengthOne.style.background = "red";
        strengthTwo.style.background = "#DDDDDD";
        strengthThree.style.background = "#DDDDDD";
        strengthFour.style.background = "#DDDDDD";
    } else if (strongRegex.test(pwd.value)) {
        strengthDefault.style.background = "green";
        strengthOne.style.background = "green";
        strengthTwo.style.background = "green";
        strengthThree.style.background = "green";
        strengthFour.style.background = "green";
    } else if (mediumRegex.test(pwd.value)) {
        strengthDefault.style.background = "orange";
        strengthOne.style.background = "orange";
        strengthTwo.style.background = "orange";
        strengthThree.style.background = "#DDDDDD";
        strengthFour.style.background = "#DDDDDD";
    } else {
        strengthDefault.style.background = "red";
        strengthOne.style.background = "red";
        strengthTwo.style.background = "#DDDDDD";
        strengthThree.style.background = "#DDDDDD";
        strengthFour.style.background = "#DDDDDD";
    }
});

// Fetch User Country
// fetch("https://ipapi.co/country_calling_code/")
//     .then((response) => response.text())
//     .then((response) => {
//         document
//             .querySelector("#dial")
//             .setAttribute("value", response);
//     });

// fetch("https://ipapi.co/country_name/")
//     .then((response) => response.text())
//     .then((response) => {
//         document
//             .querySelector("#country")
//             .setAttribute("value", response);
//     });

// fetch("https://ipapi.co/country/")
//     .then((response) => response.text())
//     .then((response) => {
//         var dat = response.toLowerCase();
//         var ss = "/public/custom/img/flags/svg/" + dat + ".svg";

//         document.querySelector("#cor").setAttribute("src", ss);
//         document.querySelector("#cor").setAttribute("width", "20");
//         document.querySelector("#cor").setAttribute("height", "13");
//     });
