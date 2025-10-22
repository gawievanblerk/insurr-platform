# Common Issues

This page covers the most frequently encountered issues and their solutions for the Insurr Platform.

## Login and Authentication Issues

### Cannot Login to Platform

**Problem**: User cannot access the platform despite having valid credentials.

**Solutions**:

1. **Check Tenant/Subdomain**:
   - Ensure you're accessing the correct tenant subdomain
   - Intermediary users must specify their tenant in the login
   - Carrier users can access without specifying tenant

2. **Verify Credentials**:
   - Confirm username and password are correct
   - Check if account has been suspended or deactivated
   - Contact your tenant administrator to verify account status

3. **Browser Issues**:
   - Clear browser cache and cookies
   - Try a different browser or incognito/private mode
   - Ensure JavaScript is enabled

4. **Network Connectivity**:
   - Check internet connection
   - Verify firewall settings allow access to platform
   - Try accessing from a different network

### Multi-Factor Authentication Problems

**Problem**: Unable to complete MFA verification.

**Solutions**:

1. **TOTP Token Issues**:
   - Ensure device time is synchronized
   - Try generating a new token after 30 seconds
   - Verify the authenticator app is correctly configured

2. **Backup Codes**:
   - Use backup codes if TOTP fails
   - Contact support if backup codes are unavailable
   - Request MFA reset from tenant administrator

## Policy Management Issues

### Policy Not Appearing in System

**Problem**: New policy doesn't show up in the system after submission.

**Solutions**:

1. **Check Approval Status**:
   - Policy may be pending carrier approval
   - Check the "Pending Approvals" section
   - Contact carrier user if approval is delayed

2. **Underwriting Review**:
   - Policy may be under underwriting review
   - Additional documentation may be required
   - Check for outstanding requirements notifications

3. **System Processing**:
   - Allow up to 30 minutes for system processing
   - Refresh the page or clear browser cache
   - Check "Recently Submitted" applications

### Unable to Generate Quote

**Problem**: Quote generation fails or returns errors.

**Solutions**:

1. **Client Information**:
   - Ensure all required fields are completed
   - Verify RSA ID number format (13 digits)
   - Confirm client age is within acceptable range (18-75)

2. **Product Configuration**:
   - Check if product is available in client's province
   - Verify coverage amount is within product limits
   - Ensure intermediary is authorized for the product

3. **System Validation**:
   - Review error messages for specific field issues
   - Check FICA compliance status
   - Verify client doesn't have existing policy conflicts

## FICA Compliance Issues

### FICA Verification Failed

**Problem**: Client fails FICA verification checks.

**Solutions**:

1. **Document Quality**:
   - Ensure documents are clear and legible
   - Upload high-resolution scans or photos
   - Verify all document pages are included

2. **Document Types**:
   - Use acceptable proof of identity documents
   - Ensure proof of address is recent (within 3 months)
   - Verify document authenticity and validity

3. **RSA ID Validation**:
   - Confirm RSA ID number is entered correctly
   - Check that ID document matches entered details
   - Verify ID hasn't expired

### Outstanding FICA Requirements

**Problem**: Client has outstanding FICA documentation requirements.

**Solutions**:

1. **Document Checklist**:
   - Review the complete FICA requirements checklist
   - Upload any missing documentation
   - Ensure all documents meet quality standards

2. **Enhanced Due Diligence**:
   - High-risk clients may require additional documentation
   - Provide source of income verification
   - Complete enhanced risk assessment if required

## Claims Processing Issues

### Claim Submission Rejected

**Problem**: Claim is rejected during submission.

**Solutions**:

1. **Required Documentation**:
   - Ensure death certificate is included
   - Provide certified copies of ID documents
   - Include completed claim form with all signatures

2. **Policy Status**:
   - Verify policy was in force at time of death
   - Check premium payment status
   - Confirm waiting periods have been satisfied

3. **Beneficiary Information**:
   - Verify beneficiary details are correct and current
   - Ensure beneficiary ID documents are valid
   - Complete beneficiary verification process

### Slow Claims Processing

**Problem**: Claim is taking longer than expected to process.

**Solutions**:

1. **Standard Processing Times**:
   - Simple claims: 5-10 working days
   - Complex claims: 15-30 working days
   - Investigation required: 30-60 working days

2. **Documentation Review**:
   - Check for any outstanding documentation requests
   - Respond promptly to any additional information requests
   - Ensure all submitted documents are complete and legible

3. **Investigation Process**:
   - Some claims require additional investigation
   - Cooperate fully with investigation requests
   - Contact claims department for status updates

## Commission and Payment Issues

### Commission Not Received

**Problem**: Expected commission payment hasn't been received.

**Solutions**:

1. **Payment Schedule**:
   - Commission payments are typically monthly
   - Check the commission payment schedule
   - Verify commission period and payment dates

2. **Banking Details**:
   - Ensure banking details are correct and current
   - Update banking information if changed
   - Verify account is active and can receive deposits

3. **Commission Calculation**:
   - Review commission statements for accuracy
   - Check if policies have lapsed affecting commission
   - Contact finance department for commission queries

### Premium Collection Issues

**Problem**: Premium collections are failing or inconsistent.

**Solutions**:

1. **Debit Order Setup**:
   - Verify debit order mandate is correctly signed
   - Ensure bank account details are accurate
   - Check sufficient funds are available

2. **Payment Method Changes**:
   - Update payment method if bank details changed
   - Switch to alternative payment method if needed
   - Set up payment reminders for manual payments

## System Performance Issues

### Slow Page Loading

**Problem**: Platform pages load slowly or timeout.

**Solutions**:

1. **Browser Optimization**:
   - Clear browser cache and temporary files
   - Disable unnecessary browser extensions
   - Update browser to latest version

2. **Network Issues**:
   - Check internet connection speed
   - Try accessing during off-peak hours
   - Contact IT support if using corporate network

3. **System Load**:
   - Platform may experience high usage during peak times
   - Retry operation after a few minutes
   - Contact support if issues persist

### File Upload Problems

**Problem**: Cannot upload documents or files fail to process.

**Solutions**:

1. **File Requirements**:
   - Maximum file size: 10MB per file
   - Supported formats: PDF, JPG, PNG, TIFF
   - Ensure files are not password protected or corrupted

2. **Browser Settings**:
   - Enable JavaScript and cookies
   - Allow pop-ups from the platform domain
   - Try using a different browser

3. **Network Stability**:
   - Ensure stable internet connection during upload
   - Avoid uploading multiple large files simultaneously
   - Retry upload if connection is interrupted

## Mobile Access Issues

### Platform Not Working on Mobile

**Problem**: Platform functionality is limited or broken on mobile devices.

**Solutions**:

1. **Browser Compatibility**:
   - Use Chrome, Safari, or Firefox on mobile
   - Ensure browser is updated to latest version
   - Clear mobile browser cache

2. **Responsive Design**:
   - Some features may be optimized for desktop use
   - Rotate device to landscape mode for better experience
   - Use desktop version for complex operations

3. **Mobile App**:
   - Check if official mobile app is available
   - Download app from official app store only
   - Update app to latest version if available

## Getting Additional Help

### Escalation Process

If the above solutions don't resolve your issue:

1. **Document the Problem**:
   - Note exact error messages
   - Record steps that led to the issue
   - Capture screenshots if helpful

2. **Contact Support**:
   - Use the in-platform support chat
   - Email support with detailed description
   - Call support hotline for urgent issues

3. **Provide Information**:
   - Include your username and tenant information
   - Specify browser and operating system
   - Attach relevant screenshots or error logs

### Support Channels

- **In-Platform Chat**: Available 24/7 for immediate assistance
- **Email Support**: support@insurr.com (response within 4 hours)
- **Phone Support**: +27-21-555-0123 (business hours: 8 AM - 6 PM)
- **Knowledge Base**: [Help Center](https://help.insurr.com)

### Emergency Contacts

For critical system issues affecting business operations:

- **Emergency Hotline**: +27-21-555-0199 (24/7)
- **Escalation Email**: escalation@insurr.com
- **Status Page**: [https://status.insurr.com](https://status.insurr.com)

---

**Tip**: Most issues can be resolved quickly by following the troubleshooting steps above. Always check the [Knowledge Base](https://help.insurr.com) for the latest solutions and updates.