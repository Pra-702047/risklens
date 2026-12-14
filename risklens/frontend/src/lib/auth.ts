// OTP/JWT session handling against the backend's phone-OTP flow.
import { apiClient } from "./api-client";

export async function requestOtp(phone: string) {
  return apiClient("/auth/login", { method: "POST", body: JSON.stringify({ phone }) });
}

export async function verifyOtp(phone: string, otp: string) {
  const result = await apiClient("/auth/verify-otp", {
    method: "POST",
    body: JSON.stringify({ phone, otp }),
  });
  localStorage.setItem("risklens_token", result.access_token);
  return result;
}
