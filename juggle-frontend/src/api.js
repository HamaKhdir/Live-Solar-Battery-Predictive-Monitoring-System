import axios from 'axios';

const API = axios.create({
    baseURL: 'http://127.0.0.1:8000/api/', // ناونیشانی سێرڤەرەکەی دیجانگۆ
});

export const fetchBatteries = () => API.get('batteries/');