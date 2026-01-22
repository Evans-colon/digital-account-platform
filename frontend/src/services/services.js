import api from './api';

export const accountService = {
    getAccount: () => api.get('/accounts/me/'),
    register: (data) => api.post('/accounts/register/', data),
    login: (data) => api.post('/accounts/login/', data),
};

export const transactionService = {
    getTransactions: () => api.get('/transactions/'),
    transfer: (data) => api.post('/transactions/transfer/', data),
    deposit: (data) => api.post('/transactions/deposit/', data),
};
