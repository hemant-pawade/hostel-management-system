#!/usr/bin/env python3
"""
Test JWT functions directly
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.security import create_access_token, decode_token
from app.core.config import settings
import jwt
from datetime import datetime, timezone

def test_jwt_direct():
    """Test JWT functions directly"""
    print("🔍 Direct JWT Test")
    print("=" * 40)
    
    print(f"SECRET_KEY: {settings.SECRET_KEY}")
    print(f"TOKEN_EXPIRE: {settings.ACCESS_TOKEN_EXPIRE_MINUTES} minutes")
    
    # Test 1: Create and decode token
    print("\n1. Creating token...")
    test_payload = {"id": 1, "email": "admin@hostel.com", "role": "SUPER_ADMIN"}
    
    try:
        token = create_access_token(test_payload)
        print(f"✅ Token created: {token[:50]}...")
        
        # Decode with our function
        print("\n2. Decoding with our function...")
        decoded = decode_token(token)
        print(f"✅ Decoded: {decoded}")
        
        # Decode with jwt library directly
        print("\n3. Decoding with jwt library directly...")
        direct_decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        print(f"✅ Direct decoded: {direct_decoded}")
        
        # Check expiration
        exp_timestamp = direct_decoded.get('exp')
        if exp_timestamp:
            exp_datetime = datetime.fromtimestamp(exp_timestamp, tz=timezone.utc)
            now = datetime.now(timezone.utc)
            print(f"📅 Token expires: {exp_datetime}")
            print(f"📅 Current time: {now}")
            print(f"⏰ Time until expiry: {exp_datetime - now}")
            
            if exp_datetime < now:
                print("❌ Token is expired!")
            else:
                print("✅ Token is valid")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_jwt_direct()