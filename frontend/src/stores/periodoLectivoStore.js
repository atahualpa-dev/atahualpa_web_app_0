import {defineStore} from 'pinia'
import periodoLectivoService from '../services/periodoLectivoService'

const getCurrentPeriodo = async() =>{
    const periodo = await periodoLectivoService.getCurrentPeriodoLectivo();
    return {
        id: periodo.id,
        nombre: periodo.nombre,
        inicio: periodo.inicio,
        finalizacion: periodo.finalizacion,
        en_curso: periodo.en_curso,
        eliminado: periodo.eliminado
    }
}

export const usePeriodoLectivoStore = defineStore('periodoLectivo', {
    state: () => ({
        currentPeriodo: null,
    }),
    actions: {
        async setCurrentPeriodo() {
            this.currentPeriodo = await getCurrentPeriodo();
        },
    },
    persist: {
        storage: window.localStorage,
    },
});