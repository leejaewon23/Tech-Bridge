// src/api/notificationApi.js
import axios from 'axios'
 
const BASE = '/notifications'
 
export const notificationApi = {
  /** 1. 내 알림 목록 조회 (최신 50개) */
  getAll: () => axios.get(BASE + '/'),
 
  /** 2. 전체 읽음 처리  PATCH /notifications/read-all */
  markAllAsRead: () => axios.patch(BASE + '/read-all'),
 
  /** 3. 단일 읽음 처리  PATCH /notifications/{id}/read */
  markAsRead: (id) => axios.patch(`${BASE}/${id}/read`),
}