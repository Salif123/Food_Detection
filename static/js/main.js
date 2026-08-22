$(document).ready(function () {
    // Init
    $('.image-section').hide();
    $('.loader').hide();
    $('#result').hide();
    $('#nutrition-card').hide();

    // Upload Preview
    function readURL(input) {
        if (input.files && input.files[0]) {
            var reader = new FileReader();
            reader.onload = function (e) {
                $('#imagePreview').css('background-image', 'url(' + e.target.result + ')');
                $('#imagePreview').hide();
                $('#imagePreview').fadeIn(650);
            }
            reader.readAsDataURL(input.files[0]);
        }
    }
    
    $("#imageUpload").change(function () {
        $('.image-section').show();
        $('#btn-predict').show();
        $('#result').text('').hide();
        $('#nutrition-card').hide();
        readURL(this);
    });

    // Predict & Analyze
    $('#btn-predict').click(function () {
        var form_data = new FormData($('#upload-file')[0]);

        // Show loading animation
        $(this).hide();
        $('.loader').show();
        $('#result').hide();
        $('#nutrition-card').hide();

        // Make prediction by calling api /predict
        $.ajax({
            type: 'POST',
            url: '/predict',
            data: form_data,
            contentType: false,
            cache: false,
            processData: false,
            async: true,
            success: function (data) {
                $('.loader').hide();
                
                var resultText = "";
                var nutritionObj = null;

                if (typeof data === 'object' && data !== null) {
                    resultText = data.result || "Classification Complete";
                    nutritionObj = data.nutrition;
                } else {
                    try {
                        var parsed = JSON.parse(data);
                        resultText = parsed.result;
                        nutritionObj = parsed.nutrition;
                    } catch (e) {
                        resultText = data;
                    }
                }

                $('#result').fadeIn(600).html('<strong>Result:</strong> ' + resultText);

                if (nutritionObj) {
                    $('#nutr-calories').text(nutritionObj.calories || 0);
                    $('#nutr-protein').text(nutritionObj.protein || 0);
                    $('#nutr-carbs').text(nutritionObj.carbs || 0);
                    $('#nutr-fats').text(nutritionObj.fats || 0);
                    $('#nutr-fiber').text(nutritionObj.fiber || 0);
                    $('#nutr-health-tip').text(nutritionObj.health_tip || "Enjoy in moderation as part of a balanced diet.");
                    $('#nutrition-card').fadeIn(800);
                }
                
                console.log('Prediction & Nutrition analysis success!');
            },
            error: function (xhr, status, error) {
                $('.loader').hide();
                $('#btn-predict').show();
                $('#result').fadeIn(600).html('<span class="text-danger">Error processing request. Please try again.</span>');
            }
        });
    });

});
