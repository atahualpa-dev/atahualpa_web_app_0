import {defineStore} from 'pinia'

export const useUserStore = defineStore('user', {
    state: () => ({
        id:null,
        username:'',
        groups: [],
    }),

    actions: {
        setUserData(data){
            this.id = data.user_id;
            this.username = data.username;
            this.groups = data.groups || [];
        },
        clearUser(){
            this.id = null;
            this.username = '';
            this.groups = [];
        }
    },
    persist:{
        storage: window.localStorage
    }
});