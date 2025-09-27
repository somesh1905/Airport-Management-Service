import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000',
})

export const getFlights = () => api.get('/flights').then(r => r.data)
export const addFlight = (payload) => api.post('/flights', payload).then(r => r.data)
export const getPassengers = () => api.get('/passengers').then(r => r.data)
export const addPassenger = (payload) => api.post('/passengers', payload).then(r => r.data)
export const askQuery = (question) => api.post('/query', { question }).then(r => r.data)

export default api







