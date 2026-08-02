import cv2

# ----------------------------------------------------
# Function: check_blur
# Purpose : Check whether the fingerprint image is blurry
# ----------------------------------------------------
def check_blur(image_path):
    """
    Reads an image, converts it to grayscale,
    calculates the blur score using Laplacian variance,
    and returns the result.
    """

    # Step 1: Read the image
    image = cv2.imread(image_path)

    # Step 2: Check if image exists
    if image is None:
        print("Error: Image not found!")
        return None

    # Step 3: Convert image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Step 4: Calculate Laplacian Variance
    blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()

    # Step 5: Decide if image is blurry
    is_blurry = blur_score < 10

    # Step 6: Return results
    return {
    "blur_score": round(float(blur_score), 2),
    "is_blurry": bool(is_blurry)
    }
    

# ----------------------------------------------------
# Function: check_brightness
# Purpose : Check image brightness
# ----------------------------------------------------

def check_brightness(image_path):

    # Read image
    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image not found!")
        return None

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Calculate average brightness
    brightness = gray.mean()

    # Thresholds
    DARK_THRESHOLD = 50
    BRIGHT_THRESHOLD = 210

    # Check brightness
    too_dark = brightness < DARK_THRESHOLD
    too_bright = brightness > BRIGHT_THRESHOLD

    return {
        "brightness": round(float(brightness), 2),
        "too_dark": bool(too_dark),
        "too_bright": bool(too_bright)
    }    


# ----------------------------------------------------
# Function: check_glare
# Purpose : Detect overexposed (glare) regions
# ----------------------------------------------------

def check_glare(image_path):

    # Read image
    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image not found!")
        return None

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Threshold for glare
    GLARE_THRESHOLD = 240

    # Count pixels brighter than threshold
    glare_pixels = (gray > GLARE_THRESHOLD).sum()

    # Total pixels in image
    total_pixels = gray.size

    # Calculate glare fraction
    glare_fraction = glare_pixels / total_pixels

    # Check if glare exceeds 5%
    has_glare = glare_fraction > 0.05

    return {
        "has_glare": bool(has_glare),
        "glare_fraction": round(float(glare_fraction), 4)
    }
    
   
# ----------------------------------------------------
# Function: check_roi
# Purpose : Check fingerprint coverage in the image
# ----------------------------------------------------

def check_roi(image_path):

    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image not found!")
        return None

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Binary threshold
    _, binary = cv2.threshold(
        gray,
        100,
        255,
        cv2.THRESH_BINARY
    )

    # Count foreground pixels
    foreground_pixels = cv2.countNonZero(binary)

    total_pixels = binary.size

    roi_fraction = foreground_pixels / total_pixels

    ROI_THRESHOLD = 0.30

    roi_complete = roi_fraction >= ROI_THRESHOLD

    return {
        "roi_fraction": round(float(roi_fraction), 4),
        "roi_complete": bool(roi_complete)
    }    
    

# ----------------------------------------------------
# Function: check_ridge_clarity
# Purpose : Measure fingerprint ridge clarity
# ----------------------------------------------------

def check_ridge_clarity(image_path):

    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image not found!")
        return None

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Calculate contrast using standard deviation
    ridge_score = gray.std()

    RIDGE_THRESHOLD = 40

    ridge_clear = ridge_score >= RIDGE_THRESHOLD

    return {
        "ridge_score": round(float(ridge_score), 2),
        "ridge_clear": bool(ridge_clear)
    }



# ----------------------------------------------------
# Function: calculate_quality_score
# Purpose : Combine all quality metrics
# ----------------------------------------------------

def calculate_quality_score(image_path):

    blur = check_blur(image_path)
    brightness = check_brightness(image_path)
    glare = check_glare(image_path)
    roi = check_roi(image_path)
    ridge = check_ridge_clarity(image_path)

    score = 0

    # Blur
    if not blur["is_blurry"]:
        score += 20

    # Brightness
    if (not brightness["too_dark"]) and (not brightness["too_bright"]):
        score += 20

    # Glare
    if not glare["has_glare"]:
        score += 20

    # ROI
    if roi["roi_complete"]:
        score += 20

    # Ridge
    if ridge["ridge_clear"]:
        score += 20

    status = "PASS" if score >= 80 else "FAIL"

    return {
        "blur": blur,
        "brightness": brightness,
        "glare": glare,
        "roi": roi,
        "ridge": ridge,
        "quality_score": score,
        "status": status
    }
    



# ======================================
# TEST AREA (Always at the bottom)
# ======================================

if __name__ == "__main__":

    image_path = "images/glare/finger1.jpg"

    result = calculate_quality_score(image_path)

    print("\n========== FINGERPRINT QUALITY REPORT ==========\n")

    print(f"Blur Score       : {result['blur']['blur_score']}")
    print(f"Brightness       : {result['brightness']['brightness']}")
    print(f"Glare Fraction   : {result['glare']['glare_fraction']}")
    print(f"ROI Fraction     : {result['roi']['roi_fraction']}")
    print(f"Ridge Score      : {result['ridge']['ridge_score']}")

    print("-----------------------------------------------")

    print(f"Quality Score    : {result['quality_score']}/100")
    print(f"Final Status     : {result['status']}")
    
    
    