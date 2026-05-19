// src/api/notificationApi.js
import api from '@/api/axios'
 
const BASE = '/notifications'
 
export const notificationApi = {
  /** 1. 내 알림 목록 조회 (최신 50개) */
  getAll: () => api.get(BASE + '/'),
 
  /** 2. 전체 읽음 처리  PATCH /notifications/read-all */
  markAllAsRead: () => api.patch(BASE + '/read-all'),
 
  /** 3. 단일 읽음 처리  PATCH /notifications/{id}/read */
  markAsRead: (id) => api.patch(`${BASE}/${id}/read`),
}
