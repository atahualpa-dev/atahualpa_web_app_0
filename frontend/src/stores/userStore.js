import {defineStore} from 'pinia'

export const useUserStore = defineStore('user', {
    state: () => ({
        id: null,
        username: '',
        groups: [],
        docente_id: null,
        docente_primer_nombre: '',
        docente_apellido_paterno: '',
        email: '',
    }),

    actions: {
        setUserData(data){
            this.id = data.user_id;
            this.username = data.username;
            this.groups = data.groups || [];
            this.docente_id = data.docente_id || null;
            this.docente_primer_nombre = data.docente_primer_nombre || '';
            this.docente_apellido_paterno = data.docente_apellido_paterno || '';
            this.email = data.email || '';
        },
        clearUser(){
            this.id = null;
            this.username = '';
            this.groups = [];
            this.docente_id = null;
            this.docente_primer_nombre = '';
            this.docente_apellido_paterno = '';
            this.email = '';
        }
        ,
        setUserDataNew(data){
            this.id = data.id;
            this.username = data.username;
            this.groups = data.groups || [];
            this.email = data.email || '';
        }
    },
    persist:{
        storage: window.localStorage
    }
});