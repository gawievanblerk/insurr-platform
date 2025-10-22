# API Authentication

The Insurr Platform API uses JSON Web Tokens (JWT) for authentication and authorization. This guide covers the authentication process, token management, and security best practices.

## Authentication Overview

The API supports multiple authentication methods depending on your integration requirements:

=== "JWT Token Authentication"
    **Primary Method** - Recommended for most API integrations
    
    - Stateless authentication using JWT tokens
    - Configurable token expiration (default: 24 hours)
    - Automatic token refresh capability
    - Role-based access control integration
    - Cross-tenant access support for carrier users

=== "API Key Authentication"
    **Service Accounts** - For server-to-server integrations
    
    - Long-lived API keys for automated systems
    - Scoped permissions based on use case
    - IP address restrictions available
    - Rate limiting and usage monitoring
    - Audit logging for all API key usage

=== "OAuth 2.0"
    **Third-Party Integrations** - For external applications
    
    - Standard OAuth 2.0 authorization code flow
    - Scope-based permissions
    - Refresh token support
    - PKCE (Proof Key for Code Exchange) for mobile apps
    - OpenID Connect for identity verification

## JWT Token Authentication

### Obtaining a Token

To obtain a JWT token, make a POST request to the authentication endpoint:

<div class="api-endpoint">
  <span class="api-method post">POST</span> /api/auth/login/
</div>

**Request Body:**
```json
{
  "username": "your_username",
  "password": "your_password",
  "tenant": "tenant_subdomain"  // Optional for carrier users
}
```

**Successful Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "Bearer",
  "expires_in": 86400,
  "user_type": "carrier|intermediary|tenant",
  "permissions": {
    "can_set_premiums": true,
    "can_approve_policies": true,
    "can_access_all_tenants": true
  },
  "tenant_info": {
    "id": 1,
    "name": "Broker ABC",
    "subdomain": "broker-abc"
  }
}
```

### Using the Token

Include the JWT token in the Authorization header of all API requests:

```http
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...
```

### Token Refresh

When your access token expires, use the refresh token to obtain a new one:

<div class="api-endpoint">
  <span class="api-method post">POST</span> /api/auth/refresh/
</div>

**Request Body:**
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "expires_in": 86400
}
```

## API Key Authentication

### Creating API Keys

API keys are created through the admin interface or by contacting support. Each API key has:

- **Unique identifier**: Used for tracking and monitoring
- **Secret key**: Used for authentication (keep secure)
- **Scoped permissions**: Limited to specific API functions
- **Expiration date**: Configurable expiration (max 1 year)
- **IP restrictions**: Optional IP address whitelist

### Using API Keys

Include your API key in the request headers:

```http
X-API-Key: your_api_key_here
X-API-Secret: your_api_secret_here
```

**Example Request:**
```bash
curl -X GET \
  https://api.insurr.com/v1/policies/ \
  -H "X-API-Key: ak_live_1234567890abcdef" \
  -H "X-API-Secret: sk_live_fedcba0987654321"
```

## OAuth 2.0 Flow

### Authorization URL

Direct users to the authorization URL to begin the OAuth flow:

```
https://api.insurr.com/oauth/authorize/?
  client_id=your_client_id&
  response_type=code&
  redirect_uri=https://yourapp.com/callback&
  scope=read:policies write:claims&
  state=random_state_string
```

### Token Exchange

Exchange the authorization code for an access token:

<div class="api-endpoint">
  <span class="api-method post">POST</span> /oauth/token/
</div>

**Request Body:**
```json
{
  "grant_type": "authorization_code",
  "client_id": "your_client_id",
  "client_secret": "your_client_secret",
  "code": "authorization_code_from_callback",
  "redirect_uri": "https://yourapp.com/callback"
}
```

## Multi-Tenant Authentication

### Carrier User Access

Carrier users have special authentication considerations:

```json
{
  "username": "carrier_user@insurr.com",
  "password": "secure_password",
  // No tenant specified - carrier users can access all tenants
}
```

**Response includes cross-tenant permissions:**
```json
{
  "user_type": "carrier",
  "permissions": {
    "can_access_all_tenants": true,
    "accessible_tenants": [
      {"id": 1, "name": "Broker ABC", "subdomain": "broker-abc"},
      {"id": 2, "name": "Agent XYZ", "subdomain": "agent-xyz"}
    ]
  }
}
```

### Tenant Switching

Carrier users can switch between tenants using a special endpoint:

<div class="api-endpoint">
  <span class="api-method post">POST</span> /api/auth/switch-tenant/
</div>

**Request Body:**
```json
{
  "tenant_id": 2,
  "tenant_subdomain": "agent-xyz"
}
```

### Intermediary User Access

Intermediary users are restricted to their tenant:

```json
{
  "username": "broker_user@brokerabc.com",
  "password": "secure_password",
  "tenant": "broker-abc"  // Required for intermediary users
}
```

**Response shows tenant restrictions:**
```json
{
  "user_type": "intermediary",
  "permissions": {
    "can_access_all_tenants": false,
    "accessible_tenants": [
      {"id": 1, "name": "Broker ABC", "subdomain": "broker-abc"}
    ]
  }
}
```

## Security Best Practices

### Token Security

!!! warning "Token Protection"
    - **Secure Storage**: Store tokens securely (never in plain text)
    - **HTTPS Only**: Always use HTTPS for token transmission
    - **Token Rotation**: Implement automatic token refresh
    - **Logout Handling**: Properly handle token invalidation on logout
    - **Expiration Monitoring**: Monitor token expiration and refresh proactively

### Rate Limiting

API requests are rate-limited based on authentication method:

| Authentication Method | Rate Limit | Burst Limit |
|----------------------|:----------:|:-----------:|
| JWT Token | 1000/hour | 100/minute |
| API Key | 5000/hour | 500/minute |
| OAuth 2.0 | 2000/hour | 200/minute |

**Rate Limit Headers:**
```http
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1609459200
```

### IP Restrictions

For enhanced security, you can restrict API access by IP address:

```json
{
  "api_key": "ak_live_1234567890abcdef",
  "allowed_ips": [
    "192.168.1.100",
    "10.0.0.0/8",
    "203.0.113.0/24"
  ]
}
```

### Audit Logging

All authentication events are logged for security monitoring:

- **Successful logins**: User, timestamp, IP address, user agent
- **Failed attempts**: Username, timestamp, IP address, failure reason
- **Token usage**: API endpoint accessed, timestamp, response status
- **Permission denied**: Attempted action, user, timestamp, reason

## Error Handling

### Authentication Errors

Common authentication error responses:

**Invalid Credentials (401):**
```json
{
  "error": "invalid_credentials",
  "error_description": "Invalid username or password",
  "error_code": "AUTH_001"
}
```

**Expired Token (401):**
```json
{
  "error": "token_expired",
  "error_description": "The access token has expired",
  "error_code": "AUTH_002"
}
```

**Insufficient Permissions (403):**
```json
{
  "error": "insufficient_permissions",
  "error_description": "User does not have permission to access this resource",
  "error_code": "AUTH_003"
}
```

**Rate Limit Exceeded (429):**
```json
{
  "error": "rate_limit_exceeded",
  "error_description": "Too many requests. Please try again later.",
  "error_code": "AUTH_004",
  "retry_after": 3600
}
```

### Error Recovery

Implement proper error handling in your applications:

```javascript
// Example error handling
async function makeAuthenticatedRequest(url) {
  try {
    const response = await fetch(url, {
      headers: {
        'Authorization': `Bearer ${accessToken}`
      }
    });
    
    if (response.status === 401) {
      // Token expired, try to refresh
      await refreshToken();
      return makeAuthenticatedRequest(url);
    }
    
    if (response.status === 429) {
      // Rate limited, wait and retry
      const retryAfter = response.headers.get('Retry-After');
      await new Promise(resolve => setTimeout(resolve, retryAfter * 1000));
      return makeAuthenticatedRequest(url);
    }
    
    return response.json();
  } catch (error) {
    console.error('API request failed:', error);
    throw error;
  }
}
```

## SDK and Libraries

### Official SDKs

We provide official SDKs for common programming languages:

=== "Python"
    ```python
    from insurr_api import InusuarrClient
    
    client = InsurrClient(
        api_key='your_api_key',
        api_secret='your_api_secret',
        environment='production'  # or 'sandbox'
    )
    
    # Authentication is handled automatically
    policies = client.policies.list()
    ```

=== "JavaScript/Node.js"
    ```javascript
    const InsurrClient = require('@insurr/api-client');
    
    const client = new InsurrClient({
      apiKey: 'your_api_key',
      apiSecret: 'your_api_secret',
      environment: 'production'
    });
    
    // Promises and async/await supported
    const policies = await client.policies.list();
    ```

=== "PHP"
    ```php
    use Insurr\ApiClient;
    
    $client = new ApiClient([
        'api_key' => 'your_api_key',
        'api_secret' => 'your_api_secret',
        'environment' => 'production'
    ]);
    
    $policies = $client->policies()->list();
    ```

### Community Libraries

Community-maintained libraries are available for additional languages. Check our [GitHub organization](https://github.com/rozitech) for the latest community contributions.

## Testing Authentication

### Sandbox Environment

Use our sandbox environment for testing:

- **Base URL**: `https://sandbox-api.insurr.com`
- **Test Credentials**: Provided upon sandbox account creation
- **Test Data**: Pre-populated with sample policies and claims
- **Rate Limits**: Higher limits for testing purposes

### Authentication Testing

Test different authentication scenarios:

```bash
# Test valid credentials
curl -X POST https://sandbox-api.insurr.com/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"test_user","password":"test_password","tenant":"test-tenant"}'

# Test invalid credentials
curl -X POST https://sandbox-api.insurr.com/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"invalid","password":"invalid"}'

# Test token usage
curl -X GET https://sandbox-api.insurr.com/api/v1/policies/ \
  -H "Authorization: Bearer your_test_token"
```

## Support

For authentication issues or questions:

- **API Documentation**: [Complete API reference](endpoints.md)
- **Technical Support**: [Contact API support team](../troubleshooting/contact-support.md)
- **Community Forum**: [Developer community discussions](https://github.com/rozitech/insurr-platform/discussions)
- **Status Page**: [API status and incident reports](https://status.insurr.com)

---

**Next**: [API Endpoints →](endpoints.md)